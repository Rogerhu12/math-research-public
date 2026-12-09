"""Physical midpoint Fourier seeds on both halves of the R607 negative meridian.

Each archived dyadic cubic Bernstein trial is defined by the node values
and physical-tau slopes in its output, using controls() below.  The solver
chooses its center only.  The residual uses the complete continuum equation.
"""
import argparse
import ctypes
import gzip
import hashlib
import struct
import json
import math
from fractions import Fraction
from pathlib import Path

import sys
import numpy as np
from scipy.fft import irfft, rfft

from r607_negative_wave_trials import FourierFlow, NORTH, SOUTH
from r607_negative_wave_reference_residual import bernstein, gauss, power_bernstein
from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA, grid
from r623_adaptive_reference_residual import Cubic, Synthesis
from r623_actual_body_transfer import compression
from r633_new_meridian_native_actions import FULL, full_rates

MID = Fraction("5.45176731631273")
ORDER = 256
UP = 1.0000001
TINY = 1e-90
FRONT = ((0, 9), (9, 17), (17, 25), (25, 33),
         (1, 9), (9, 17), (17, 25), (25, 33))


class ParityFlow(FourierFlow):
    """All four bank slots have their original even, odd, even, even parity."""
    def fun(self, coordinate, flat):
        self.calls += 1
        pos = 1-coordinate if self.backward else coordinate
        z = self.local0+self.local1*(2*pos-1)
        coeff = self.geometry[:, 3]
        for k in (2, 1, 0):
            coeff = coeff*z+self.geometry[:, k]
        d, s, g, v = coeff.T
        state = self.physical(flat)
        ph = -1j if self.odd else 1.
        phase = np.zeros((self.samples//2+1,self.columns,2),complex)
        phase[:self.n] = ph*state/self.scale[:,None,None]
        y, p = irfft(phase,n=self.samples,axis=0).transpose(2,0,1)
        freq = 3*np.arange(len(phase))[:,None]
        ya = irfft(1j*freq*phase[:,:,0],n=self.samples,axis=0)
        c = s/d
        actual = np.stack((-(p+s[:,None]*ya)/d[:,None],
                           c[:,None]*p-(g-s*c)[:,None]*ya,
                           v[:,None]*y),axis=2)
        f = rfft(actual,axis=0)[:self.n]*np.conj(ph)
        rhs = np.empty_like(state)
        rhs[:,:,0] = (f[:,:,0].real*self.lam[:,None])*self.scale[:,None]
        rhs[:,:,1] = (-1j*self.freq[:,None]*f[:,:,1]-f[:,:,2]).real*self.scale[:,None]
        if self.odd:
            rhs[0] = 0
        return rhs.ravel()*self.width*(-1 if self.backward else 1)


def controls(first, second, first_dt, second_dt, dt):
    """Exact binary64 control convention, shared by the primal and auditor."""
    scale = float(dt)/3.
    return np.stack((first,first+scale*first_dt,second-scale*second_dt,second))


def certified_geometry(path, temp):
    if digest(path)!=FULL:
        raise ValueError("wrong ground and coefficient ledger")
    with gzip.open(path,"rt") as f:
        data=json.load(f)
    nodes=np.asarray(data["nodes"],dtype=float)
    if len(nodes)!=4120 or np.any(np.diff(nodes)<=0):
        raise ValueError("incomplete material mesh")
    # full_rates originally exploits a P6 area/peak restriction. Supplying
    # a larger valid area bound makes its F return the full uniform peak.
    for j,row in enumerate(data["rows"]):
        peak=float(row["F"][1])
        if peak<0: raise ValueError("negative modulus")
        row["F"][0]=max(float(row["F"][0]),2.*(nodes[j+1]-nodes[j])*peak+TINY)
    with gzip.open(temp,"wt") as f: json.dump(data,f)
    delta=np.asarray(full_rates(temp,nodes),dtype=float)*UP+TINY
    temp.unlink()
    geom=[]
    for row in data["rows"]:
        g=row["G"]
        w,k,am,ap,odd=[float(g[x]) for x in ("w","K","amin","Amax","E")]
        # D_bank=CJ, a=1/(-CJ), D_energy^{-1}=w²(-CJ)W².
        # Both physical W≤7.279 and -C≥.242 at this actual field.
        weights=(w*math.sqrt(k*ap),.5/math.sqrt(am),w*math.sqrt(ap)*7.279)
        inv,drift=1/am,odd/am
        # The root collar extension takes balanced flux w*=0.
        typed=float(g["D0"])+g["J"]*float(row["F"][1])/.242
        potential=w*w*g["J"]*(2*k+3*float(row["F"][1])/g["W"])
        geom.append((*weights,inv,drift,odd,typed+odd*drift,potential))
    return nodes,delta,np.array(geom)*UP+TINY


def select(bounds,a,b):
    lo=np.searchsorted(bounds,float(a)-2e-14,side="right")-1
    hi=np.searchsorted(bounds,float(b)+2e-14,side="left")
    if not 0<=lo<hi<len(bounds):raise ValueError("material cell missing")
    return slice(lo,hi)


def caps(control,width,fft,cubic,a,b,nodes,weights,basis,dbasis,odd):
    # Exact quadrature handles degree ≤6 in time and all 256+708 angles.
    # All input endpoints and controls are literal dyadic trial numbers.
    dctrl=3*np.diff(control,axis=0)/float(width)
    freq=3*np.arange(control.shape[1])
    scale=np.ones(len(freq)); scale[1:]=math.sqrt(2.)
    vals=np.einsum("qn,nmks->qmks",basis,control,optimize=True)
    vel=np.einsum("qn,nmks->qmks",dbasis,dctrl,optimize=True)
    y,p=vals.transpose(3,0,2,1)
    yt,pt=vel.transpose(3,0,2,1)
    sg=1 if odd else -1
    lines=np.stack((y,p,yt,pt,sg*freq*y,sg*freq*yt,-freq**2*y),axis=2)*scale
    tags=[odd,odd,odd,odd,1-odd,1-odd,odd]
    yh,ph,yth,pth,ya,yta,yaa=fft.grid(lines,tags).transpose(2,0,1,3)
    d,s,g,v,_,sa,ga=cubic.at(a,b,nodes)[:, :,None,:]
    defect=ph+d*yth+s*ya
    res=pth-sa*yth-s*yta-ga*ya-g*yaa+v*yh
    cb=1.415*UP*np.max(abs(control),axis=0)
    vb=1.415*UP*np.max(abs(dctrl),axis=0)
    fm=freq[:,None]
    h0,p0=cb.sum(axis=0).T
    ht0,pt0=vb.sum(axis=0).T
    ha=(fm*cb[:,:,0]).sum(axis=0)
    hta=(fm*vb[:,:,0]).sum(axis=0)
    haa=(fm**2*cb[:,:,0]).sum(axis=0)
    D,S,G,V,_,Sa,Ga=cubic.maximum
    mxg=p0+D*ht0+S*ha
    mxr=pt0+Sa*ht0+S*hta+Ga*ha+G*haa+V*h0
    # The same fixed butterfly, power evaluation and certified Gauss node
    # arithmetic as the R623 residual. Every degree and grid size is smaller.
    def gridnorm(f,mx):
        return UP*(np.sqrt(weights@np.mean(f*f,axis=2))+2e-11*mx)+TINY
    def norm(f,mx):
        return UP*(np.sqrt(weights@np.sum(f*f,axis=2))+2e-11*mx)+TINY
    return np.stack((gridnorm(defect,mxg),gridnorm(res,mxr),
                     norm(y,h0),norm(yt,ht0),norm(y*freq,ha)))


def integrated(cn,delta,g,dt):
    ng,nr,y,yt,ya=cn
    dd,ds,dg,dv=delta
    z,a,d,i,c=g[:5]
    momentum=ng+dd*yt+ds*ya
    # All entries are RMS on the very same native interval. Triangle first
    # within each slot, then L2_t of the three-slot Hilbert product.
    slots=np.stack((z*i*momentum,a*(nr+dv*y),d*(c*momentum+ds*yt+dg*ya)))
    return float(dt)*UP*np.sqrt(np.sum(slots*slots,axis=0))+TINY


def root_pad(state,geom,dt):
    fr=(3*np.arange(state.shape[0]))[:,None]
    h,p=state.transpose(2,0,1)
    norm=lambda y: UP*np.sqrt(np.sum(y*y,axis=0))+TINY
    H,P,Y=norm(h),norm(p),norm(fr*h)
    z,a,d,inv,c,odd,tr,v=geom
    slots=np.stack((z*inv*(P+odd*Y),a*v*H,d*(c*P+tr*Y)))
    return dt*UP*np.sqrt(np.sum(slots*slots,axis=0))+TINY


def run(archive,geometry,library,out,side,packet):
    south=(side=="south")
    odd=int(packet>=4)
    first,last=FRONT[packet]
    modes=np.arange(first,last)
    numbers=np.repeat(modes,2); slots=np.tile([0,1],len(modes))
    bank=CollarBank(archive,SOUTH[1],NORTH[0])
    expect={f"material-eight-shard-{i}-47927124421":h for i,h in enumerate(BANK_SHA)}
    if bank.files!=expect or len(bank.rows)!=3930:raise ValueError("banks changed")
    out.mkdir(parents=True,exist_ok=True)
    edges,delta,geom=certified_geometry(geometry,out/"uniform-peak-input.gz")
    nodes,weights=gauss(7);basis=bernstein(3,nodes);dbasis=bernstein(2,nodes)
    freq=np.arange(ORDER+1); cols=len(slots)
    flow=ParityFlow(bank,ORDER,grid(ORDER),cols);flow.odd=odd
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),flow.samples)
    state=np.zeros((len(freq),cols,2))
    state[numbers,np.arange(cols),slots]=np.where(slots==0,flow.lam[numbers],1.)
    u=flow.physical(state).copy()
    if not np.all(u[numbers,np.arange(cols),slots]==1) or np.count_nonzero(u)!=cols:
        raise ValueError("inexact midpoint launch")
    previous=MID
    total=np.zeros(cols)
    packs=[];blocks=[];old_slope=None;total_cells=0
    grid_hash=hashlib.sha256()
    intervals=[]
    for i,(header,_,_) in enumerate(bank.rows):
        a,b=map(Fraction,header[:2]);a=max(a,Fraction(SOUTH[1]));b=min(b,Fraction(NORTH[0]))
        if south: b=min(b,MID)
        else: a=max(a,MID)
        if a<b:intervals.append((i,a,b))
    if south: intervals.reverse()
    sign=-1 if south else 1
    def save():
        if not packs:return
        data=out/f"seeds-{len(blocks):03d}.npz"
        # Independent canonical packet with both endpoints. Hermite controls
        # are reconstructed from incrementing physical time, even on S.
        np.savez_compressed(data,native=[r[0] for r in packs],interval=[r[1] for r in packs],
            first=packs[0][2],first_dt=packs[0][3],values=np.stack([r[4] for r in packs]),
            slopes=np.stack([r[5] for r in packs]),rms=np.stack([r[6] for r in packs]),
            prefix=np.stack([r[7] for r in packs]),sigma=[r[8] for r in packs],sign=sign,odd=odd,modes=numbers,slots=slots)
        blocks.append(dict(name=data.name,sha256=digest(data),cells=len(packs),
                           firstNative=packs[0][0],lastNative=packs[-1][0]))
        packs.clear()
    for i,a,b in intervals:
        origin,terminal=(b,a) if south else (a,b)
        if origin!=previous:raise ValueError("gap in original time")
        width=b-a
        step=flow.prepare(i,float(a),float(b),south)
        new_slope=flow.physical(flow.fun(0.,state.ravel()))/(sign*flow.width)
        start_slope=new_slope if old_slope is None else old_slope
        # Fixed explicit RK4 is just a trial generator. The C0 cubic defect
        # below includes its integration error and every unrepresented mode.
        steps=max(1,math.ceil(1./step));h=1./steps
        x=state.ravel().copy()
        for j in range(steps):
            t=j/steps
            k1=flow.fun(t,x)
            k2=flow.fun(t+h/2,x+h/2*k1)
            k3=flow.fun(t+h/2,x+h/2*k2)
            k4=flow.fun((j+1)/steps,x+h*k3)
            x=x+(h/6)*(k1+2*k2+2*k3+k4)
        state=x.reshape(state.shape)
        nxt=flow.physical(state)
        ns=flow.physical(flow.fun(1.,x))/(sign*flow.width)
        if not np.isfinite(nxt).all() or not np.isfinite(ns).all():raise ArithmeticError("nonfinite physical seed")
        ctr=controls(nxt,u,ns,start_slope,width) if south else controls(u,nxt,start_slope,ns,width)
        cc=Cubic(bank,i,fft)
        rms=caps(ctr,width,fft,cc,a,b,nodes,weights,basis,dbasis,odd)
        sel=select(edges,a,b)
        error=np.max(delta[sel],axis=0)+compression(header)[0]
        ge=np.max(geom[sel],axis=0)
        total=np.nextafter(total+integrated(rms,error*UP+TINY,ge,width),np.inf)
        if not np.isfinite(total).all():raise ArithmeticError("invalid true dual price")
        v=bank.coeff(i)[3,:,:709].copy()
        v[:,1:]*=2.
        cmax=np.max(power_bernstein(cc.physical[:,3,:]))
        vtheta=UP*np.sum(abs(v)*(3*np.arange(v.shape[1])))+TINY
        # V_c approximates -2 z_b^2 J_b, J_b<2.4, |z_b²-z_A²|<2e-7.
        # A common zero on an unresolved root cell is allowed for this
        # particular material test. The trial and its certified defect remain.
        potmax=cmax+1e-10*cc.maximum[3]+UP*np.pi*vtheta/(3*flow.samples)+TINY
        z2=max(0.,float((-potmax-compression(header)[0][3])/4.8/UP-2e-7))
        sigma=math.sqrt(z2)/(2*ge[1]*UP) if z2 else 0.
        grid_hash.update(struct.pack("<qddd",i,float(a),float(b),sigma))
        packs.append((i,(float(a),float(b)),u,start_slope,nxt,ns,rms,total.copy(),sigma))
        u,old_slope,previous=nxt,ns,terminal
        total_cells+=1
        if len(packs)>=48:save()
    save()
    root=Fraction(SOUTH[1] if south else NORTH[0])
    if previous!=root:raise ValueError("incomplete exterior march")
    rootother=Fraction(SOUTH[0] if south else NORTH[1])
    span=float(abs(rootother-root))*UP+TINY
    gp=np.max(geom[select(edges,min(root,rootother),max(root,rootother))],axis=0)
    pad=root_pad(u,gp,span)
    bmass=(6.092 if south else 1.926)*math.sqrt(1.23)*UP
    errors=bmass*(total+pad)*UP+TINY
    doc=dict(side=side,packet=packet,odd=odd,order=ORDER,mid=str(MID),modes=numbers.tolist(),
        slots=slots.tolist(),cells=total_cells,endpoint=float(root),trueEndpointInterval=(SOUTH if south else NORTH),
        sigmaGridSHA256=grid_hash.hexdigest(),geometry=FULL,banks=BANK_SHA,samples=flow.samples,nodesPerCubic=7,
        modelMoments=["g","R","y","yt","ytheta"],literalInput="normalized physical theta Fourier at MID",
        rootPad=(pad*bmass).tolist(),fullScaledRowError=errors.tolist(),blocks=blocks,
        signedStateOrder=["height","increasing physical tau momentum"],trialsSource=digest(Path(__file__)))
    d=out/"packet.json";d.write_text(json.dumps(doc,sort_keys=True)+"\n")
    print("R634_TRUE_SIGNED_MIDPOINT",side,packet,total_cells,float(max(errors)),digest(d),flush=True)


def seed_cli():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("archive","geometry","library","out"):p.add_argument(n,type=Path)
    p.add_argument("side",choices=["south","north"])
    p.add_argument("packet",type=int,choices=range(8))
    o=p.parse_args()
    run(o.archive,o.geometry,o.library,o.out,o.side,o.packet)


def packet_rows(path, doc, reverse, limit=None):
    """Return whole physical-time cells in primal or exact transpose order."""
    south=doc["side"]=="south"; flipped=(south!=reverse)
    entries=doc["blocks"][::-1] if flipped else doc["blocks"]
    for record in entries:
        f=path/record["name"]
        if digest(f)!=record["sha256"]:raise ValueError("changed material seed packet")
        with np.load(f,allow_pickle=False) as z:
            values=np.concatenate((z["first"][None],z["values"]))
            slopes=np.concatenate((z["first_dt"][None],z["slopes"]))
            intervals=z["interval"];sigmas=z["sigma"];prefix=z["prefix"]
        if len(intervals)!=record["cells"]:raise ValueError("truncated material packet")
        for j in (range(len(intervals)-1,-1,-1) if flipped else range(len(intervals))):
            lo,hi=[(MID if q==float(MID) else Fraction(float(q))) for q in intervals[j]]
            u,v=(j+1,j) if flipped else (j,j+1)
            # For a reverse sweep, controls are coefficients in decreasing
            # physical time. Both stored derivatives are always positive-tau.
            inds=slice(None) if limit is None else slice(0,limit)
            b=controls(values[u,inds],values[v,inds],slopes[u,inds],slopes[v,inds],
                       (lo-hi) if reverse else (hi-lo))
            origin,end=(hi,lo) if reverse else (lo,hi)
            yield origin,end,b,float(sigmas[j]),prefix[j]


MOM=np.array([[math.comb(3,i)*sum(math.comb(4,k)/math.comb(7,i+k)
                    for k in range(j+1,5))/32. for j in range(4)] for i in range(4)])


def step_bilinear(a,b,q,prev):
    """Cell integral against every output coefficient, with constant forcing q.

    a,b are (4, angle, seed) height/pressure probe cubics in sweep order.
    prev=(int a* q,int b* q) contains both signed material prefix channels.
    The returned matrix is the integral, not the cell average.
    """
    pa,pb=prev
    A=a.transpose(0,2,1)@q
    B=b.transpose(0,2,1)@q
    cross=b.mean(axis=0)@pa-a.mean(axis=0)@pb
    Aq=np.einsum("ij,jkl->ikl",MOM,A,optimize=True)
    Bq=np.einsum("ij,jkl->ikl",MOM,B,optimize=True)
    triangle=np.sum(b@Aq-a@Bq,axis=0)
    return cross,triangle,A.mean(axis=0),B.mean(axis=0)


def absolute_pair(x,y):
    """x,y = sigma-scaled (trialA,trialB,errorA,errorB) upper norms."""
    a,b,ea,eb=x
    c,d,ec,ed=y
    return eb*c+b*ec+eb*ec+ea*d+a*ed+ea*ed


def apply_material(paths,docs,reverse=False,forcing=None,observer=None):
    """Linear work in the number of time cells at fixed seed count.

    For general use forcing(side,lo,hi,odd) returns normalized coefficients
    of a cell-constant physical momentum (angle, right hand side); observer
    receives the integrated read in every physical Fourier angle <=ORDER.
    Identity-probe mode validates the complete 0..32 material test matrix
    with a common true section weight. General forcing carries its own norm.
    """
    test=(forcing is None)
    ns=len(docs[0]["modes"])//2
    odd=docs[0]["odd"]
    nout=33 if test else ORDER+1
    nx=2*(33-odd) if test else None
    sign=-1 if reverse else 1
    prev=None; prices=np.zeros((2,2)); dmass=np.zeros((2,4))
    accum=np.zeros((2,nout,nx)) if test else None
    absolute=np.zeros((2,2)) if test else None
    measure=np.zeros(2)
    last=Fraction(NORTH[0] if reverse else SOUTH[1])
    for e in ([1,0] if reverse else [0,1]):
        for start,end,raw,sigma,res in packet_rows(paths[e],docs[e],reverse,nout):
            if start!=last:raise ValueError("material sweep is not continuous")
            last=end;h=float(abs(end-start))
            a,b=raw[:,:,::2,0],raw[:,:,1::2,0]
            if test:
                a=a*sigma;b=b*sigma
                q=np.zeros((nout,nx))
                q[odd:,e*(nout-odd):(e+1)*(nout-odd)]=np.eye(nout-odd)
            else:
                q=np.asarray(forcing(e,min(start,end),max(start,end),odd))
                if q.ndim!=2 or q.shape[0]!=nout:raise ValueError("wrong input order")
            if prev is None:prev=[np.zeros((ns,q.shape[1])),np.zeros((ns,q.shape[1]))]
            cross,tri,A,B=step_bilinear(a,b,q,prev)
            out=sign*h*(cross+h*tri)
            prev[0]+=h*A;prev[1]+=h*B
            if test:
                accum[e]+=out;measure[e]+=h*sigma
                # Uniform trial operator bounds on this cell by Frobenius.
                f=lambda t: UP*np.linalg.norm(np.max(abs(t),axis=0))+TINY
                b_e=(6.092 if e==0 else 1.926)*UP
                ee=b_e*res*UP if sigma else res*0.
                x=np.array([f(a),f(b),UP*np.linalg.norm(ee[::2])+TINY,
                            UP*np.linalg.norm(ee[1::2])+TINY])
                # True delta estimates in physical forcing are b_e times the
                # accumulated canonical residual, since sigma sqrt(a_max)<=z.
                for k in range(2):
                    prices[e,k]+=h*absolute_pair(x,dmass[k])
                    absolute[e,k]+=h*(x[1]*dmass[k,0]+x[0]*dmass[k,1])
                prices[e,e]+=h*h/2*absolute_pair(x,x)
                absolute[e,e]+=h*h*x[0]*x[1]
                dmass[e]+=h*x
            else:observer(e,min(start,end),max(start,end),odd,out)
    if last!=Fraction(SOUTH[1] if reverse else NORTH[0]):
        raise ValueError("wrong physical endpoint")
    if test:
        # Binary64 reductions: fewer than 4120 cells, 257 angular terms,
        # 9 paired seeds, and 16 products in the local triangle; absolute
        # roundoff bounded by 1e-9 times their operator-norm majorant.
        rnd=1e-9*absolute+TINY
        return accum[:,odd:].reshape(2,nout-odd,2,nout-odd),prices*UP+rnd,rnd,measure


def joined(folder,out):
    found={}
    for f in folder.rglob("packet.json"):
        d=json.loads(f.read_text())
        k=(d["side"],d["packet"])
        if k in found or d["trialsSource"]!=digest(Path(__file__)) or d["geometry"]!=FULL:
            raise ValueError("duplicate or inconsistent bundle")
        found[k]=(f.parent,d)
    if set(found)!={(s,p) for s in ("south","north") for p in range(8)}:
        raise ValueError("missing midpoint packet")
    out.mkdir(parents=True,exist_ok=True)
    for side in ("south","north"):
        if len({found[side,p][1]["sigmaGridSHA256"] for p in range(8)})!=1:
            raise ValueError("incompatible physical input weights")
    aa=np.ones((4,1,1));bb=np.array([0.,1./3,2./3,1.]).reshape(4,1,1)
    _,tri,_,_=step_bilinear(aa,bb,np.ones((1,1)),[np.zeros((1,1))]*2)
    if abs(float(tri[0,0])-1/6)>1e-14:
        raise ValueError("free causal orientation or within-cell moment")
    summary=[];sweeps=[]
    for packet in range(8):
        pairs=[found[(s,packet)] for s in ("south","north")]
        paths,docs=zip(*pairs)
        p,pe,pr,measure=apply_material(paths,docs)
        t,te,tr,check=apply_material(paths,docs,True)
        swap=t.transpose(2,3,0,1)
        for e in range(2):
            for k in range(2):
                if np.linalg.norm(p[e,:,k,:]-swap[e,:,k,:])>pr[e,k]+tr[k,e]+TINY:
                    raise ArithmeticError("forward and transpose exceed arithmetic budgets")
        if not np.allclose(measure,check,rtol=1e-10,atol=1e-30):
            raise ValueError("inconsistent common weight")
        data=out/("signed-%02d.npz"%packet)
        np.savez_compressed(data,primal=p,adjoint=t,primalError=pe,adjointError=te,
                            roundoff=pr,integratedWeight=measure)
        summary.append(dict(packet=packet,sha256=digest(data),sideWeightedMeasure=measure.tolist(),
            fullEndpointHS=[float(UP*np.linalg.norm(d["fullScaledRowError"])) for d in docs],
            packetDigests=[digest(q/"packet.json") for q in paths]))
        sweeps.append((p,pe))
    for odd in (0,1):
        values=sweeps[4*odd:4*odd+4]
        joined_value=sum(v[0] for v in values)
        joined_error=UP*sum(v[1] for v in values)+TINY
        file=out/("actual-projected-%s.npz"%("odd" if odd else "even"))
        np.savez_compressed(file,matrix=joined_value,radius=joined_error,
                            means="2 physical time halves; reads integral in normalized material theta")
    span=np.array([float(MID-Fraction(SOUTH[1])),float(Fraction(NORTH[0])-MID)])*UP
    gain=np.array([6.092,1.926]);qprice=np.zeros((2,2))
    for e,k in [(0,0),(1,0),(1,1)]:
        qprice[e,k]=UP*.3951*gain[e]*gain[k]*7/math.sqrt(.066)/(3*33)*span[e]*span[k]/(2 if e==k else 1)
    hs=np.array([r["fullEndpointHS"] for r in summary])
    joint=[[float(UP*np.linalg.norm(hs[4*p:4*p+4,e])) for e in range(2)] for p in range(2)]
    allradius=UP*sum(v[1] for v in sweeps)+TINY
    receipt={"fullProjectedRadiusIncludingMixedParity":allradius.tolist(),
             "fullUnprojectedRadiusIncludingMixedParity":(UP*(allradius+qprice)+TINY).tolist(),
             "jointEndpointHSByParityAndHalf":joint,"all130EndpointHS":(UP*np.sqrt(np.sum(hs*hs,axis=0))).tolist(),
             "omittedWholeMidpointWronskian":qprice.tolist(),"packets":summary,"modes":65,"canonicalSeeds":130,
             "scope":"true physical middle projection P32; outside-P32 Wronskian remains in (4)",
             "directSumOrder":"(south,north) for each physical parity; mean only in even",
             "matrices":{f.name:digest(f) for f in out.glob("actual-projected-*.npz")}}
    (out/"signed-material-input-and-transpose.json").write_text(json.dumps(receipt,sort_keys=True)+"\n")
    print("R634_SIGNED_PHYSICAL_OPERATOR",json.dumps(receipt,sort_keys=True),flush=True)


if __name__=="__main__":
    if len(sys.argv)==4 and sys.argv[1]=="join":
        joined(Path(sys.argv[2]),Path(sys.argv[3]))
    else:seed_cli()
