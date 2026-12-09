"""Read the R607 closed angle rectangles at common optical times and price two shears."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = (4.671418214845624, 6.230920331077978)
FAR = (4.67218, 6.23017)
SLO, SHI = .68584564320159, .68584564320161
FLOOR, CEILING = .7369748, 1.216867
START, END, SHIFT = .000009, .000019, 3.01e-12
MU = ((20.35, 20.54), (2.1964, 2.27355))
FOOT_X = 128000.
SLOTS = ("beta","gamma","R","beta_sq","fixed_b","fixed_bx","fixed_R","fixed_bsq","central_regular",
         "regular_upper","negative_regular_lower")
LEVELS = (0, 7, 47, 355, 1024, 8192, 80000, 170000)


def up(x):
    return np.maximum(0., x)*(1+1e-10)+1e-75


def mag(x):
    return np.max(np.abs(x),axis=-1)


def single(parent, name):
    path, = parent.rglob(name)
    return path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class OpticalBins:
    """Max of each function on all boxes meeting each fixed, graded optical interval."""
    def __init__(self):
        half = .5*2**(-np.arange(32*48+1)/32)
        self.edges = np.unique(np.r_[0.,half,1-half,1.])
        self.count = len(self.edges)-1
        self.base = 1 << (self.count-1).bit_length()
        self.tree = np.zeros((2*self.base,len(SLOTS)))
        self.tree[:,-2:] = -np.inf
        self.insertions = 0

    def put(self, a, b, values):
        a,b = np.broadcast_arrays(a,b)
        if np.any(a>b) or not np.isfinite(values).all():
            raise ArithmeticError("empty optical box or unbounded shear")
        i = np.clip(np.searchsorted(self.edges,a.ravel(),"left")-1,0,self.count-1)+self.base
        j = np.clip(np.searchsorted(self.edges,b.ravel(),"right"),1,self.count)+self.base
        vals = np.broadcast_to(values,(*a.shape,len(SLOTS))).reshape(-1,len(SLOTS))
        self.insertions += len(i)
        while np.any(i<j):
            left = (i<j) & (i%2==1)
            right = (i<j) & (j%2==1)
            if np.any(left):
                np.maximum.at(self.tree,i[left],vals[left])
            if np.any(right):
                np.maximum.at(self.tree,j[right]-1,vals[right])
            i=(i+1)//2
            j=j//2

    def finish(self):
        block = 1
        while block < self.base:
            parent = self.tree[block:2*block]
            for parity in (0,1):
                child = self.tree[2*block+parity:4*block:2]
                np.maximum(child,parent,out=child)
            block *= 2
        return self.tree[self.base:self.base+self.count]


class PhysicalInputs:
    def __init__(self, data, notes):
        cert = json.loads((notes/"2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json").read_text())
        clock, jets = [single(data,k) for k in ("r607-wave-clock.json","actual-r607-bivariate-jets.npz")]
        if digest(clock)!=cert["metricSHA256"] or digest(jets)!=cert["fieldSHA256"]:
            raise ValueError("changed explicit field or meridional clock")
        self.clock = sorted(json.loads(clock.read_text()),key=lambda x:x["l"])
        self.l = np.array([c["l"] for c in self.clock])
        self.r = np.array([c["r"] for c in self.clock])
        if np.any(self.r[:-1]!=self.l[1:]) or self.l[0]>ROOT[0]+START-2e-14 or self.r[-1]<ROOT[1]-START+2e-14:
            raise ValueError("clock does not cover the open negative annulus")
        with np.load(jets) as f:
            self.nodes,self.reg,self.sleeve,self.sl,self.sr,self.grid,self.low = [
                f[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
        qs=np.array([c["q"] for c in self.clock])
        dt=self.r-self.l
        lower=np.where((self.l>=ROOT[0]+SHIFT)&(self.r<=ROOT[1]-SHIFT),
                       dt*np.sqrt(np.maximum(0.,qs[:,0]))*(1-1e-12),0.)
        upper=up(dt*np.sqrt(np.maximum(0.,qs[:,1])))
        # Include the entire possible missing terminal sliver before or after
        # the available clock endpoint; sqrt(q)<1 on the whole lock.
        self.before=np.cumsum(np.r_[0.,lower[:-1]])*(1-1e-10)
        self.after=np.cumsum(np.r_[0.,lower[:0:-1]])[::-1]*(1-1e-10)
        self.through=up(np.cumsum(upper))+max(0.,self.l[0]-ROOT[0]+SHIFT)+2e-14
        self.from_right=up(np.cumsum(upper[::-1])[::-1])+max(0.,ROOT[1]-self.r[-1]+SHIFT)+2e-14

    def excess(self,l,r):
        i=np.searchsorted(self.nodes,l,"right")-1
        j=np.searchsorted(self.grid,l,"right")-1
        if np.any(i<0) or np.any(j<0) or np.any(r>self.nodes[i+1]) or np.any(r>self.grid[j+1]):
            raise ValueError("interval crossed a material knot")
        extra=self.reg[i]+self.low[j]
        extra=extra+(l<self.sl[i])[:,None,None]*self.sleeve[i,0]
        extra=extra+(r>self.sr[i])[:,None,None]*self.sleeve[i,1]
        return extra*1.0000001+1e-130


def coeffs(h,ha,h3,q,qp,Q,H,A,Aplus,Aminus,c,drift_gap,lplus,hplus,lminus,hminus,chi,chip,regular,upper_reg=0.,minus_lower_reg=0.):
    # Absolute upper inputs except signed slope limits r_{+,-}>0.
    z=np.sqrt(q)
    rsum=lplus+lminus
    prod=lplus*lminus
    slope=np.minimum(lplus,lminus)
    diff=up(np.maximum(1/lplus-1/hminus,1/lminus-1/hplus))
    tx=up(diff/(6*z))
    # dx at fixed s = tx D_sigma + (Q r_sigma)^-1 d/dX.
    max_dA=up(np.maximum(Aplus,Aminus)+H*A)
    ax=up(tx*max_dA+110/(Q*slope))
    ratio_rx=up(tx*(H+3*drift_gap*FOOT_X/rsum)+2*FOOT_X/(Q*slope*rsum))
    xx=up(1/(Q*slope)+3*c*tx)
    beta=up(chi*A*h*(1/lplus+1/lminus)/(2*z))
    gamma=up(chi*A*h*diff/(2*z))
    # H cancels in D_d(A0/(r_++r_-)); sum |d-c_sigma|=|c_+-c_-|.
    mean_A=up(np.maximum(Aplus,Aminus))
    primitive=up(2*A/(z*rsum))
    b=up(chi*primitive*h)
    bx=up(chip*tx*primitive*h+chi*(2*h*ax/(z*rsum)
           +primitive*(tx*h3+xx*ha/3+h*(tx*qp/(2*q)+ratio_rx))))
    common=up((chi*(h*(mean_A+A*qp/(2*q))+c*A*ha)+chip*A*h)/(q*prod))
    fixed=up(common+chi*h*3*A*drift_gap*FOOT_X/(rsum*q*prod))
    return np.stack(np.broadcast_arrays(beta,gamma,common,up(beta*beta),b,bx,
                                       fixed,up(b*b),regular,upper_reg,minus_lower_reg),axis=-1)



def interval_product(a,b):
    pts=np.stack((a[...,0]*b[...,0],a[...,0]*b[...,1],a[...,1]*b[...,0],a[...,1]*b[...,1]))
    return np.stack((np.min(pts,axis=0),np.max(pts,axis=0)),axis=-1)


def sector_clocks(data,tapes):
    # X(y) is fixed across the original reconstruction. For a fixed X in
    # every sector, 2*s_tau=z*(rp+rm)-Q*c0*(rp-rm). Integrate from both
    # actual turning cores, keeping signed time increments and both lifts.
    costs=[]
    for part,sha in enumerate(tapes):
        path=single(data,f"r607-signed-material-{part:02d}.npz")
        if digest(path)!=sha:raise ValueError("changed signed clock tape")
        with np.load(path) as f:
            t=f["rows"][:,:2]
            g=f["physical"][:,[0,6,7,10,11]].astype(float)
            z=np.sqrt(f["clock"][:,0].astype(float))[:,None,:]
        Q,cp,cm,rp,rm=(g[:,k] for k in range(5))
        cd=(cp+cm)/2
        diff=rp-rm[...,::-1]
        val=(interval_product(z,rp+rm)-interval_product(Q,interval_product(cd,diff))[...,::-1])/2
        direct=interval_product(Q,interval_product(cm,rm)-interval_product(cp,rp)[...,::-1])/2
        val[...,0]=np.maximum(val[...,0],direct[...,0])-1e-12
        val[...,1]=np.minimum(val[...,1],direct[...,1])+1e-12
        if np.any(val[...,0]>val[...,1]) or np.max(np.abs(val))>100:
            raise ArithmeticError("characteristic time identity failed")
        costs.append(val*(t[:,1]-t[:,0])[:,None,None])
    d=np.concatenate(costs)
    core=[]
    for i,(mlo,mhi) in enumerate(MU):
        t=abs(FAR[i]-ROOT[i])
        core.append(np.array([FLOOR*np.sqrt(mlo)*(t-SHIFT-2e-14)**1.5*(2/3)*(1-1e-10),
                              CEILING*np.sqrt(mhi)*(t+SHIFT+2e-14)**1.5*(2/3)*(1+1e-10)]))
    pre=core[0]+np.cumsum(d,axis=0)-d
    end=np.array([SLO,SHI])-core[1][::-1]-(np.cumsum(d[::-1],axis=0)[::-1]-d)[...,::-1]
    lo=np.maximum(pre[...,0]+np.minimum(d[...,0],0),end[...,0]-np.maximum(d[...,1],0))
    hi=np.minimum(pre[...,1]+np.maximum(d[...,1],0),end[...,1]-np.minimum(d[...,0],0))
    # <18546 binary64 additions, total absolute increments <157.
    return lo-2e-9,hi+2e-9

def read_parts(data, notes, bins):
    path, = [f for f in data.rglob("summary.json") if "tapes" in json.loads(f.read_text())]
    summary=json.loads(path.read_text())
    tapes=summary["tapes"]
    if len(tapes)!=16 or summary["cells"]!=18545 or summary["interior"]!=list(FAR):
        raise ValueError("not the joined sixteen measured shards")
    p=PhysicalInputs(data,notes)
    sLo,sHi=sector_clocks(data,tapes)
    last=FAR[0]
    total=0
    for part,sha in enumerate(tapes):
        path=single(data,f"r607-signed-material-{part:02d}.npz")
        if digest(path)!=sha:raise ValueError("changed angular rectangle")
        with np.load(path,allow_pickle=False) as f:
            rows,geom,rad,fees=[f[k] for k in ("rows","physical","clock","fees")]
        if rows[0,0]!=last or np.any(rows[1:,0]!=rows[:-1,1]):
            raise ValueError("noncontinuous chunk")
        last=rows[-1,1]
        first=total
        total+=len(rows)
        for start in range(0,len(rows),32):
            rr=rows[start:start+32];g=geom[start:start+32].astype(float);w=rad[start:start+32].astype(float)
            f=fees[start:start+32];l,r=rr[:,0],rr[:,1]
            i=np.searchsorted(p.l,l,"right")-1
            if np.any(r>p.r[i]):raise ValueError("changed radial clock cells")
            q=w[:,0,0,None];qp=mag(w[:,1])[:,None];Q=g[:,0,:,0]
            ap,am=g[:,10,:,0],g[:,11,:,0];bp,bm=g[:,10,:,1],g[:,11,:,1]
            if min(np.min(q),np.min(Q),np.min(ap),np.min(am))<=0:raise ArithmeticError("nonpositive physical density")
            signed_lo=(g[:,8,:,0]-g[:,9,:,1])/6-2e-14
            signed_hi=(g[:,8,:,1]-g[:,9,:,0])/6+2e-14
            alo=np.maximum(FLOOR*p.before[i]*(1-1e-10),SLO-CEILING*p.from_right[i])
            ahi=np.minimum(CEILING*p.through[i],SHI-FLOOR*p.after[i]*(1-1e-10))
            encl=slice(first+start,first+start+len(rr))
            lo=np.maximum(np.maximum(signed_lo,sLo[encl]),alo[:,None]-2e-14)/SHI-1e-12
            hi=np.minimum(np.minimum(signed_hi,sHi[encl]),ahi[:,None]+2e-14)/SLO+1e-12
            h,ha=f[:,7,None],f[:,8,None]
            h3=p.excess(l,r)[:,3,0,None]
            qhi=w[:,0,1,None]; gap=up(2*np.sqrt(qhi)/Q)
            c=np.maximum(mag(g[:,6]),mag(g[:,7]))
            ell=up((1/ap+1/am)/(2*np.sqrt(q)))
            recip=np.stack(((1/bp+1/bm)/(2*np.sqrt(qhi))*(1-1e-10),ell),axis=-1)
            signed=interval_product(g[:,12],recip)
            pad=up(mag(signed))*1e-10+1e-12
            rows_val=coeffs(h,ha,h3,q,qp,Q,mag(g[:,1])/Q,mag(g[:,3]),mag(g[:,4]),
                           mag(g[:,5]),c,gap,ap,bp,am,bm,1.,0.,up(mag(g[:,12])*ell),signed[...,1]+pad,-signed[...,0]+pad)
            bins.put(lo,hi,rows_val)
        print("READ_TRUE_MATERIAL_CHUNK",part,len(rows),sha,flush=True)
    if total!=18545 or last!=FAR[1]:raise ValueError("lost a material interval")
    return p



def near_turns(p,bins):
    cuts=np.unique(np.r_[p.nodes,p.sl,p.sr,p.grid])
    extra_measure=0.
    core_regular=0.
    restored=0.
    pieces=0
    for side,(mlo,mhi) in enumerate(MU):
        sign=1-2*side
        rt=ROOT[side]
        zcoef=2*CEILING*np.sqrt(mhi)/3
        # |U3| <= A h3/(mu_lo*t*r_min^2). At fixed flat angle
        # dist(s,end)<=zcoef*t^{3/2}; integrate dist^{-2/3} at the end.
        h3core=(3.264e-7,1.1e-6)[side]
        extra_measure+=up(3*zcoef*np.sqrt(END+SHIFT)*1.515*h3core/(.6299*.89*mlo*FLOOR**2))
        # Bulk and face are the positive t^{-1/2} and t^{1/2}
        # material majorants of the R617 real potential on the whole .0008.
        core_regular+=up((CEILING/FLOOR)*np.sqrt(mhi/mlo)*
                         ((7.129497+21.209019,23.448799+.728640)[side]))
        # The acceleration removed by the old regular comparator has support
        # 1/z<29. Use its global .00030 raw point bound, and degree 1062.
        # Its weak-domain angular derivative is <=1062 times the same bound.
        # This is solely an additive comparison term for U_regular.
        x=.00030/.89**2
        max_change=up(2*29**2*((4000+30*7*29**2/4)*x+50*1062*x)/FLOOR)
        restored+=up(zcoef*.0008**1.5*max_change)
        for m in p.clock:
            l0,r0=m["l"],m["r"]
            low,high=sorted((sign*(l0-rt),sign*(r0-rt)))
            far=sign*(FAR[side]-rt)
            if low>=far or high<=START-2e-14:continue
            start,end=sorted((rt+sign*max(START-2e-14,low),rt+sign*min(high,far)))
            mesh=np.unique(np.r_[start,cuts[np.searchsorted(cuts,start,"right"):np.searchsorted(cuts,end,"left")],
                                  [rt+sign*e for e in (START,END) if start<rt+sign*e<end],end])
            if len(mesh)<2:continue
            l,r=mesh[:-1],mesh[1:]
            a,b=np.minimum(sign*(l-rt),sign*(r-rt)),np.maximum(sign*(l-rt),sign*(r-rt))
            a=np.maximum(START-2e-14,a-2e-14)
            b=b+2e-14
            tlo,thi=a-SHIFT,b+SHIFT
            q=tlo*mlo*(1-1e-10);zmax=np.sqrt(thi*mhi)
            if np.any(q<=0):raise ArithmeticError("uncut singular multiplier")
            vals=p.excess(l,r)
            h,ha,h3=vals[:,2,0],vals[:,2,1],vals[:,3,0]
            chi=up(np.clip((b-START)/(END-START),0.,1.))
            cut=(a<=END) & (b>=START)
            chip=np.where(cut,1.00000001/(END-START),0.)
            gap=up(2*zmax/.16)
            v=coeffs(h,ha,h3,q,up(max(abs(x) for x in m["qt"])),.16,.03,
                     up(1.515/(m["w"][0]*.6299)),1500.,1500.,4.,gap,
                     FLOOR,CEILING,FLOOR,CEILING,chi,chip,0.)
            low_s=2*FLOOR*np.sqrt(mlo)/3*tlo**1.5/SHI*(1-1e-10)
            high_s=up(zcoef*thi**1.5/SLO)
            lower,upper=(low_s,high_s) if side==0 else (1-high_s,1-low_s)
            bins.put(lower-1e-12,upper+1e-12,v)
            pieces+=len(l)
    return up(extra_measure),up(core_regular),up(restored),pieces


def reduce_prices(bins,env,extra,core_regular,restored):
    # The Wronskian of the raw conjugate Jost pair is at least 2|3j|.
    # At j=0 the midpoint beta law gives W0 > .63.
    dv=up(np.diff(bins.edges)*SHI)
    left,right=bins.edges[:-1],bins.edges[1:]
    active=np.any(env[:,:8]>0.,axis=1)
    sine=np.sin(np.pi*np.minimum(left,1-right))*(1-1e-11)
    if np.any(sine[active]<=0):raise ArithmeticError("active shear reached the endpoint")
    rate=np.zeros_like(sine)
    rate[active]=up(4.59/(6*sine[active]))
    beta,gamma,R,beta2,fixed,bx,RR,b2,reg,upper_reg,minus_lower_reg=env.T
    turns=[(2/3)*CEILING*np.sqrt(z[1])*(.0008+2*SHIFT)**1.5/SLO for z in MU]
    free=(left>turns[0]+1e-12)&(right<1-turns[1]-1e-12)
    if not np.isfinite(env[free,-2:]).all():raise ValueError("angular hull omitted a central optical bin")
    center=np.zeros_like(reg)
    center[free]=(upper_reg[free]-minus_lower_reg[free])/2
    centered=reg.copy()
    centered[free]=up(np.maximum(upper_reg[free]-center[free],center[free]+minus_lower_reg[free]))
    env[:,-2:][~np.isfinite(env[:,-2:])]=0.
    def integ(v):return float(up(np.sum(dv*v)))
    output={}
    for L in LEVELS:
        n=max(1,3*L)
        # For L>0 use the homogeneous norm |3D|. For the whole circle
        # use sqrt(1+(3D)^2) and retain its zero. Orthogonal masks commute
        # with both norms. Triangle at H1 and interpolation down to H1/2.
        comp=up(np.sqrt(fixed*(fixed+3*bx/n)))
        amp=2**(1/3)*(1.000001 if L else 3.25)
        pure=amp*(integ(2*(1+rate/n)*comp+(RR+b2)/n)+extra/n)
        common_reg=amp*(integ(reg)+core_regular+restored)/n
        finite={}
        if L:
            for N in (355,8192,80000,170000,2**20,2**28,2**48):
                if N<L:continue
                shift=np.sqrt(N/L)
                val=amp*(integ(2*shift*((1+rate/n)*beta+gamma)+(R+beta2)/n)+extra/n)
                finite[str(N)]=float(up(val))
        output[str(L)]={"unboundedFixedShear":float(up(pure)),"regularGenerator":float(up(common_reg)),
                        "finiteSymmetricShear":finite}
    return dict(integrals={name:integ(env[:,i]) for i,name in enumerate(SLOTS[:-2])},
                actualRadialReferenceWienerMass=integ(abs(center)),
                remainingRegularMass=integ(centered)+core_regular+restored,
                uncenteredRegularMass=integ(reg)+core_regular+restored,
                activeBins=int(np.count_nonzero(active)),rawCore=extra,regularCore=core_regular,
                conservativeAccelerationRestore=restored,prices=output)


def run(data,notes,out):
    bins=OpticalBins()
    inputs=read_parts(data,notes,bins)
    extra,reg,restored,pieces=near_turns(inputs,bins)
    env=bins.finish()
    report=reduce_prices(bins,env,extra,reg,restored)
    report.update(materialRows=18545,angles=256,nearTurnPieces=pieces,boxes=bins.insertions)
    out.mkdir(parents=True,exist_ok=True)
    dest=out/"common-optical-time-potentials.npz"
    np.savez_compressed(dest,edges=bins.edges,envelopes=env,names=np.asarray(SLOTS))
    report["tableSHA256"]=digest(dest)
    (out/"shear-costs.json").write_text(json.dumps(report,sort_keys=True)+"\n")
    print("TRUE_COMMON_TIME_SHEARS",json.dumps(report,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("data",type=Path);p.add_argument("notes",type=Path)
    p.add_argument("out",type=Path); args=p.parse_args();run(args.data,args.notes,args.out)
