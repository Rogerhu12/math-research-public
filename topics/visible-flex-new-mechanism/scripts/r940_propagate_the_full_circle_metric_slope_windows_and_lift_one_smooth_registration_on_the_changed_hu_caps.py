"""Solve whole-circle slope windows on the physically changed Hu caps and test the complete lifted registrations."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import make_interp_spline
import r940_change_the_two_returned_hu_images_by_positive_radial_and_angular_material_averages_and_price_their_shared_metric as avg

aligned=avg.aligned
fitted=avg.fitted
M=64
TAU=2*np.pi
RADIAL=np.linspace(.095,1.039,21)
PHASE=np.arange(-22,23)


def smoothstep(r,a,b):
    u=np.clip((r-a)/(b-a),0.,1.);d=b-a
    return (u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2/d,60*u*(1-u)*(1-2*u)/d**2)


def taper(r):
    a=smoothstep(r,.019,.085);b=smoothstep(r,1.041,1.053)
    return a[0]*(1-b[0]),a[1]*(1-b[0])-a[0]*b[1],a[2]*(1-b[0])-2*a[1]*b[1]-a[0]*b[2]


def jackson(raw,nu):
    # Square of a Fejer kernel. Degree 30 < 64, so the shifted weights on the
    # 64 source labels sum to one, even between labels.
    L=16;f=1-abs(np.arange(-L+1,L))/L;co=np.convolve(f,f);co=co[len(co)//2:];co/=co[0]
    nodes=raw[[0,1,3]].reshape(3,-1,nu,3)[:,:,::nu//M,:]
    return np.fft.rfft(nodes,axis=2)[:,:,:len(co),:]*co[None,None,:,None]/M


def field(raw,C,r,nu,phase,slope,accel):
    k=np.arange(C.shape[2]);pad=np.zeros((len(r),nu//2+1,3),complex)
    mult=np.exp(1j*phase[:,None]*k[None,:])[:,:,None]
    def evaluate(i,order):
        pad[:,:len(k)]=nu*C[i]*mult*(1j*k[None,:,None])**order
        return np.fft.irfft(pad,n=nu,axis=1)
    y=np.stack((evaluate(0,0),evaluate(1,0),evaluate(0,1),evaluate(2,0),evaluate(1,1),evaluate(0,2)))
    chi,dr,dd=taper(r);ix=np.flatnonzero((r<.085)|(r>1.041))
    if len(ix):
        shifts=nu*phase[ix]/TAU;rounded=np.rint(shifts).astype(int)
        if max(abs(shifts-rounded))>2e-8:raise ArithmeticError('the original collar must use aligned true world values')
        theta=(np.arange(nu)[None,:]+rounded[:,None])%nu
        old=raw.reshape(6,len(r),nu,3)[:,ix[:,None],theta,:];dy=y[:,ix]-old
        y[:,ix]=old+avg.multiply_weight(dy,(chi[ix],dr[ix],dd[ix]))
    dp=slope[:,None,None];d2=accel[:,None,None];y[3]+=2*dp*y[4]+dp**2*y[5]+d2*y[2]
    y[4]+=dp*y[5];y[1]+=dp*y[2]
    return y.reshape(6,-1,3)


def construction(c,parent,make):
    phys,tags,knots,old=aligned.recover(parent,make,c['tube'])
    hist=json.loads(next(parent.rglob('true-early-curvature-disks-and-protected-signed-hu-material-marks.json')).read_text())
    mix=json.loads(next(parent.rglob('radial-and-angular-physical-hu-averages-of-the-returned-paired-caps.json')).read_text())
    row=min(mix['independent'],key=lambda x:avg.merit(x['sections']))
    co=np.array(row['coefficients']);orbit=tuple(hist['material_clock'])
    def anchored(n,nu,r,times):
        # The recovered parent constructs its true physical collars from both
        # endpoint templates and its original sixteen material disk centers.
        needed=np.unique(np.r_[r,[tag[0] for tag in tags],np.asarray(c['Plate'].SPANS).ravel()])
        physical,rs=phys(n,nu,needed,np.unique(np.r_[0.,times,1.]))
        return {float(t):physical[float(t)] for t in times},rs
    def bank(sites,nu,n,times):
        if not np.any(co):
            raw,rs=anchored(n,nu,sites,times);points=avg.repair.cartesian(rs,nu)
            ids=avg.true_indices(rs,sites);sections={}
            for t,y in raw.items():
                changed=avg.repair.change(y,points,hist['fields'],t,mix['reference_end'],mix['reference_gain'])
                z=changed.reshape(6,len(rs),nu,3)[:,ids].reshape(6,-1,3)
                sections[t]=(z,jackson(z,nu))
            return sections
        raw=avg.make_bank(c,anchored,hist['fields'],mix['reference_gain'],mix['reference_end'],sites,nu,n,times,(0,.3,1.035))
        obj={}
        for t in times:
            z,ref=avg.changed(raw,t,co);obj[t]=(z,jackson(z,nu))
        return obj
    return bank,orbit,row


def base_phase(r,t,orbit):
    k,a,b=orbit
    return np.asarray(aligned.taper(r,a,b))*(t*k*TAU/64)


def native_metrics(y,nr,nu):
    z=y.reshape(6,nr,nu,3);a,b=z[1:3]
    return np.sum(a*a,axis=2),np.sum(a*b,axis=2),np.sum(b*b,axis=2)


def latitude_data(z,base,nr,nu):
    e,f,g=native_metrics(z,nr,nu);ee,ff,gg=native_metrics(base,nr,nu);dg=ee*gg-ff*ff
    rows=[]
    for j in PHASE:
        E,F,G=(np.roll(v,-int(j)*nu//64,axis=1) for v in (e,f,g));dd=E*G-F*F
        if min(G.min(),dd.min(),dg.min())<=0.:raise ArithmeticError('singular true circle metric')
        D=dd/dg;A=gg*G/dg;xc=ff/gg-F/G;trmin=G/gg+gg*dd/(dg*G)
        rows.append((D,A,xc,trmin))
    return np.asarray(rows).transpose(1,2,0,3)


def intervals(data,eps):
    D,A,xc,T=data;u=1+eps;l=max(0.,1-eps)
    bound=u+D/u
    if l>0.:bound=np.minimum(bound,l+D/l)
    ok=np.all((D<=u*u)&(D>=l*l)&(bound>=T),axis=-1)
    dx=np.sqrt(np.maximum(0.,(bound-T)/A));lo=np.max(xc-dx,axis=-1);hi=np.min(xc+dx,axis=-1)
    return np.where(ok,lo,np.inf),np.where(ok,hi,-np.inf)


def path(data,baseline,eps):
    lo,hi=intervals(data,eps);nr,n=lo.shape;c=n//2
    cost=np.full(n,np.inf);cost[c]=0.;back=[]
    for i,dr in enumerate(np.diff(RADIAL)):
        s=(PHASE[None,:]-PHASE[:,None])*TAU/(64*dr)
        allow=(s+baseline[i]>=lo[i,:,None])&(s+baseline[i]<=hi[i,:,None])
        allow&=(s+baseline[i+1]>=lo[i+1,None,:])&(s+baseline[i+1]<=hi[i+1,None,:])
        tab=np.where(allow,cost[:,None]+dr*s*s+1e-5*PHASE[None,:]**2,np.inf)
        j=np.argmin(tab,axis=0);cost=tab[j,np.arange(n)];back.append(j)
    if not np.isfinite(cost[c]):return None
    out=[c]
    for j in reversed(back):out.append(int(j[out[-1]]))
    return PHASE[out[::-1]]*TAU/64


def solve(bank,orbit,t,ref,nu):
    r=RADIAL;bp=base_phase(r,t,orbit);z,C=bank[t]
    zero=np.zeros_like(r);p=field(z,C,r,nu,bp[0],zero,zero)
    data=latitude_data(p,ref,len(r),nu)
    lo=0.;hi=2.
    while hi<256. and path(data,bp[1],hi) is None:hi*=2
    best=path(data,bp[1],hi)
    if best is None:raise ArithmeticError('the finite phase lattice disconnected at every tested error')
    for _ in range(28):
        e=(lo+hi)/2;v=path(data,bp[1],e)
        if v is None:lo=e
        else:hi=e;best=v
    return best,[lo,hi]


def phase_at(r,t,orbit,tc,dc,gain):
    j=np.clip(np.searchsorted(tc,t,side='right')-1,0,len(tc)-2);s=(t-tc[j])/(tc[j+1]-tc[j]);s=s*s*(3-2*s)
    vals=gain*((1-s)*dc[j]+s*dc[j+1]);sp=make_interp_spline(RADIAL,vals,k=5,
              bc_type=([(1,0.),(2,0.)],[(1,0.),(2,0.)]))
    p=base_phase(r,t,orbit);i=(r>=RADIAL[0])&(r<=RADIAL[-1])
    for d in range(3):p[d,i]+=sp(r[i],nu=d)
    return p


def run(c,parent,make,geom,saved):
    bank,orbit,old=construction(c,parent,make);tc=np.arange(abs(orbit[0])+1)/abs(orbit[0])
    n=64;small=bank(RADIAL,n,107,tc);zero=np.zeros_like(RADIAL);ref=field(*small[0.],RADIAL,n,zero,zero,zero)
    delta=[zero.copy()];rec=dict(orbit=orbit,physical_parent_metric=avg.merit(old['sections']),radial_knots=RADIAL.tolist(),time_knots=tc.tolist(),lattice=[],independent=[])
    out=c['out']/'attained-hu-full-latitude-schur-windows-and-lifted-registered-worlds.json'
    def save():
        tmp=out.with_suffix('.partial');tmp.write_text(json.dumps(rec,separators=(',',':')));tmp.replace(out)
    for t in tc[1:]:
        v,eps=solve(small,orbit,float(t),ref,n);delta.append(v);rec['lattice'].append(dict(t=float(t),epsilon_on_discrete_edges=eps,phase=v.tolist()));save()
    dc=np.asarray(delta);nu=192;steps=abs(orbit[0])*3
    tt=np.unique(np.rint(steps*np.r_[tc,np.linspace(0.,1.,11),[max(old['sections'],key=lambda row:row[key])['t'] for key in ('gram','focal','ordinary','opposite')]]).astype(int))/steps
    sites=np.unique(np.r_[RADIAL,np.linspace(.00135,1.059,146),np.asarray(c['Plate'].SPANS).ravel(),
                          (.019,.085,1.041,1.053),.5*(RADIAL[:-1]+RADIAL[1:]),saved])
    sites=sites[(sites>.001)&(sites<1.0599)]
    full=bank(sites,nu,207,tt);zero=np.zeros_like(sites);ref=field(*full[0.],sites,nu,zero,zero,zero)
    for gain in (0.,.25,.5,.75,1.):
        rows=[]
        for t in tt:
            bp=phase_at(sites,float(t),orbit,tc,dc,gain)
            z=field(*full[t],sites,nu,*bp);r=aligned.inspect(z,ref,sites,nu,c['flag'],c['tube'],t==1.);r['t']=float(t);rows.append(r)
        rec['independent'].append(dict(gain=gain,sections=rows));save()
        print('ACTUAL FREE-RADIAL HU CLOCK AFTER ITS COMPLETE SLOPE WINDOW',gain,aligned.angular.peaks(rows),rows[-1]['signed'],flush=True)
    return rec


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return aligned.disks.actual.run(c,p,continuation=run)
    aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
