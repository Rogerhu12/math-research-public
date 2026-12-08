"""Galerkin incidence e355 in 145 modes and a conservative hybrid pressure witness."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
from scipy.linalg import solveh_banded
from r607_south_physical_dtn import CollarBank,DEGREE,digest,shapes
from r607_south_conormal_witness import (antiderivative,bounds,coordinate,correction,
    even_fourier_tables,gauss_certificate,norm,polynomial_radii)
from r607_south_angular_pressure import make_pressure,evaluate
from r607_north_conormal import NorthBank,north_bounds,north_correction

MODES=np.arange(283,428)


class Padded:
    """The immutable cubic tape ends at 708. Higher model coefficients are zero."""
    def __init__(self,base,trial_modes):
        self.base=base
        self.maxmode=int(trial_modes[-1])
        self.rows,self.starts,self.files=base.rows,base.starts,base.files
        self.last=None

    def coeff(self,k):
        if self.last!=k:
            c=self.base.coeff(k)
            assert c.shape[:2]==(4,4) and np.all(c[:,:,709:]==0)
            self.c=np.pad(c[:,:,:709],((0,0),(0,0),(0,2*self.maxmode+1-709)))
            self.last=k
        return self.c


def element(bank, lo, hi, basis, modes):
    # Root incidence is sqrt(2) cos(3 j theta); angular pairing is dtheta/(2 pi).
    i, j = modes[:, None], modes[None, :]
    difference, total = np.abs(i-j), i+j
    count = DEGREE+1
    result = np.zeros((count, len(modes), count, len(modes)))
    xi, weights = np.polynomial.legendre.leggauss(DEGREE+3)
    h = hi-lo
    s = lo
    cell = max(0, np.searchsorted(bank.starts, s, side="right")-1)
    while s < hi:
        a, b = bank.rows[cell][0][:2]
        r = min(b, hi)
        if r <= s:
            raise ValueError("invalid integration overlap")
        u = ((s-lo)+(r-lo)+(r-s)*xi)/(2*h)
        v = ((s-a)+(r-b)+(r-s)*xi)/(b-a)
        powers = np.column_stack((np.ones_like(v),v,v*v,v**3))
        center = np.einsum("tv,cvj->tcj",powers,bank.coeff(cell))
        d, m, g, v0 = center.transpose(1,0,2)
        d = -(d[:,difference]+d[:,total])
        m = 3*j*(m[:,total]+np.sign(j-i)*m[:,difference])
        g = -9*i*j*(g[:,difference]-g[:,total])-(v0[:,difference]+v0[:,total])
        height = np.stack([p(u) for p in basis],axis=1)
        slope = np.stack([p.deriv()(u)/h for p in basis],axis=1)
        w = weights*(r-s)/2
        def integrated(f, first, second):
            time = (w[:,None,None]*first[:,:,None]*second[:,None,:]).reshape(len(w),-1)
            x = time.T@f.reshape(len(w),-1)
            return x.reshape(count,count,len(modes),len(modes)).transpose(0,2,1,3)
        cross = integrated(m,slope,height)
        result += integrated(d,slope,slope)+cross+cross.transpose(2,3,0,1)+integrated(g,height,height)
        cell += 1
        s = r
    size = count*len(modes)
    block = result.reshape(size,size)
    return (block+block.T)/2


def trial(bank,nodes,out):
    knots,basis=shapes()
    nmod=len(MODES); degree=len(knots)-1
    size=nmod*(1+degree*(len(nodes)-1)); blocksize=len(knots)*nmod
    band=np.zeros((blocksize,size))
    inc=(MODES==355).astype(float)
    rhs=np.zeros(size)
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        local=element(bank,a,b,basis,MODES)
        first=i*degree*nmod
        for d in range(blocksize):
            band[d,first:first+blocksize-d]+=np.diagonal(local,offset=-d)
        if i==len(nodes)-2:
            rhs[first:first+blocksize]-=local[:,-nmod:]@inc
    values=np.zeros(size);values[-nmod:]=inc
    values[nmod:-nmod]=solveh_banded(band[:,nmod:-nmod],rhs[nmod:-nmod],lower=True,
                                    check_finite=True)
    idx=degree*np.arange(len(nodes)-1)[:,None]+np.arange(degree+1)[None,:]
    fields=values.reshape(-1,nmod)[idx,:][:,:,:,None]
    if not (np.all(np.isfinite(fields)) and np.all(fields[0,0]==0) and
            np.array_equal(fields[1:,0],fields[:-1,-1]) and
            np.array_equal(fields[-1,-1,:,0],inc)):
        raise ValueError('inconsistent dyadic trial')
    file=out/'wide-trial-355.npz'
    np.savez_compressed(file,nodes=nodes,local=knots,modes=MODES,launches=[355],trial=fields,
                        bank=json.dumps(bank.files,sort_keys=True))
    return knots,fields,file


def true_pad(bank,start,pad,tip,tip_radius,delta_fn,reads):
    """Direct complete canonical-pressure defect for constant e355 on the pad."""
    mass=np.where(reads==0,1.,2.); freq=3*reads
    ds=dt=0.
    for j,(header,*_) in enumerate(bank.rows):
        lo,hi=header[:2]
        l,r=max(lo,start),min(hi,start+pad+2e-15)
        if r<l:
            continue
        c=bank.coeff(j);delta,dd=delta_fn(header[2:6])
        mid=coordinate(l,r,lo,hi,0.)
        error=(r-l)/(hi-lo)+5e-14
        center=np.array([1.,mid,mid**2,mid**3])@c[1]
        model=np.zeros((4,c.shape[-1]));model[1]=center
        st=even_fourier_tables(model,reads,np.array([355]))[1][:,0]/np.sqrt(2.)
        slope=2*np.sum(abs(c[1])*np.arange(4)[:,None])
        abserror=1065*(error*slope+4e-12*np.sum(abs(c[1])))+tip_radius
        rem=(st-tip)*np.sqrt(mass)
        ds=max(ds,np.linalg.norm(rem)*(1+1e-11)+abserror+1065*delta[1])
        dt=max(dt,np.linalg.norm(freq*rem)*(1+1e-11)+freq[-1]*abserror+
               1065*(dd[1]+1065*delta[1]))
    if not ds: raise ValueError('uncovered true terminal pad')
    return ds*(1+1e-9),dt*(1+1e-9)


def measure(root,old,out,side,reuse):
    n=side=='north'
    top=-6.23092033107969 if n else 4.67141821484540
    pad=3.5e-12 if n else 4e-13
    floor=.0185 if n else .0215
    lf=3.043 if n else 1.276
    mu=.00277 if n else .00275
    port=11.866690 if n else 20.98694
    cb=north_bounds if n else bounds;deltafn=north_correction if n else correction
    srcsha=('9d612a24170f229be8cfedf2c07f3968536b84f0562939ee120a957e3a9493e9' if n else
            '8b892c00a9c1d9e84870433b017eb93d7f2f61fbe4cedf3fbc758e3b32a21fa4')
    if digest(old)!=srcsha: raise ValueError('old reference identity')
    with np.load(old,allow_pickle=False) as zz:
        manifest=json.loads(str(zz['bank'])); nodes=zz['nodes']
        modes=zz['modes'] if reuse else MODES
        if reuse:
            assert n and zz['launches'][8]==355 and np.array_equal(modes,np.arange(319,392))
            local,fields,trial_file=zz['local'],zz['trial'][:,:,:,8:9],old
    reads=np.arange(709+modes[-1])
    assert len(nodes)==129 and nodes[-1]==top
    anchor=(NorthBank if n else CollarBank)(root,nodes[0],top+pad+3e-15)
    bank=Padded(anchor,modes)
    if len(manifest)!=24 or manifest!=bank.files: raise ValueError('original cubic identity')
    out.mkdir(exist_ok=True,parents=True)
    if not reuse:
        local,fields,trial_file=trial(bank,nodes,out)
    knots,polynomial=make_pressure(bank,nodes,local,reads,modes,fields)
    integrated=np.isin(reads,modes)|(reads==0)
    freq=3*reads;mass=np.where(reads==0,1.,2.)
    gx,gw=leggauss(9);gauss_certificate(gx,gw)
    basis=legvander(gx,7).T*(gw/2)*(2*np.arange(8)+1)[:,None]
    primitive=antiderivative(gx,7)
    widths=np.array([1e-9,1e-7,1e-6,1e-5,.00003,.0001,.0003,.0007,.001,.002,.003,.0058])
    gates=np.unique(np.r_[top-widths,top-.0059985,
                [top-1e-9*2**i for i in range(26) if 1e-9*2**i<1/16]])
    p0=np.zeros(np.sum(integrated));perr=0.
    energy=np.zeros_like(widths);zero=energy.copy();free=energy.copy()
    parts=[];rates=[]; gram=0.;gfee=0.
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        hc,hr,vr=polynomial_radii(fields[i],local,b-a)
        pc,pr,pdr=polynomial_radii(polynomial[i],knots,b-a)
        # The exterior reference pressure is interpolated, the retained part integrated.
        ext=~integrated;pr0=norm(pr[ext]*np.sqrt(mass[ext])[:,None])
        prdt=norm(pdr[ext]*np.sqrt(mass[ext])[:,None])
        prdiv=norm(pdr[ext]*np.sqrt(mass[ext])[:,None]/freq[ext,None])
        eh,et,ea=norm(hr),norm(vr),norm(hr*(3*modes[:,None]))
        l=a;j=max(0,bank.starts.searchsorted(l,side='right')-1)
        while l<b:
            hdr=bank.rows[j][0];lo,hi=hdr[:2]
            ix=np.searchsorted(gates,l,side='right')
            r=min(b,hi,gates[ix] if ix<len(gates) else b)
            width=r-l
            if width<=0: raise ValueError('empty common cell')
            u=(coordinate(l,r,a,b,gx)+1)/2
            H,T=evaluate(hc,u,b-a);H/=np.sqrt(2.);T/=np.sqrt(2.)
            G=H*(3*modes[None,:,None]);P,Pt=evaluate(pc,u,b-a)
            tau=coordinate(l,r,lo,hi,gx);c=bank.coeff(j)
            coeff=np.einsum('tk,ckm->tcm',np.column_stack([np.ones_like(tau),tau,tau*tau,tau**3]),c)
            S=np.empty_like(P);Pb=np.empty_like(P)
            A=(2*np.sum(abs(c),axis=(1,2))-np.sum(abs(c[:,:,0]),axis=1))*(1+1e-10)+1e-140
            nh,nt,ng=[norm(arr,1)*np.sqrt(2.) for arr in (H,T,G)]
            pe=(A[0]*(et+6e-13*nt)+A[1]*(ea+6e-13*ng))*(1+1e-10)+1e-135
            qe=(A[1]*(et+6e-13*nt)+A[2]*(ea+6e-13*ng))*(1+1e-10)+1e-135
            ve=A[3]*(eh+6e-13*nh)*(1+1e-10)+1e-135
            for k in range(9):
                d,st,sr,g,v=even_fourier_tables(coeff[k],reads,modes)
                Pb[k]=d@T[k]+st@H[k]
                Q=sr@T[k]+g@H[k];V=v@H[k]
                S[k]=V+freq[:,None]*Q
                gram+=width*gw[k]*np.sum(Pb[k,modes]*T[k]+Q[modes]*G[k]+V[modes]*H[k])
                for vec,mag,er,other in ((Pb[k],nt[k],pe[k],et),(Q,ng[k],qe[k],ea),(V,nh[k],ve[k],eh)):
                    z=norm(vec*np.sqrt(mass)[:,None])
                    gfee+=float(np.asarray(width*gw[k]/2*(er*(mag+other)+z*other+2e-12*z*mag)).item())*(1+1e-10)
            ss=S[:,integrated,0];sp=basis@ss
            P[:,integrated,0]=p0+width/2*(primitive@sp)
            sn=np.max(np.linalg.norm(ss*np.sqrt(mass[integrated])[None,:],axis=1))
            abs0=np.linalg.norm(p0*np.sqrt(mass[integrated]))
            se=np.max(ve+(3*modes[-1])*qe)*(1+1e-10)
            ei=perr+width*(18*se+1.4e-10*sn)+3e-14*abs0
            perr=(perr+width*(se+1.2e-12*sn)+6e-15*(abs0+width*sn))*(1+1e-13)+1e-135
            p0+=width*sp[0]
            rp=Pb-P;rs=Pt-S;rs[:,integrated,:]=0.
            def ln(z,weights):
                return float(np.sqrt(width/2*np.einsum('t,m,tmq,tmq->',gw,weights,z,z,optimize=True))*(1+2e-11)+1e-140)
            rt=np.sqrt(width)*(1+1e-12);two=np.full(len(modes),2.)
            hh,pp,aa=[ln(z,two)+rt*float(e.item()) for z,e in ((H,eh),(T,et),(G,ea))]
            delta,dd=deltafn(hdr[2:6])
            gfee+=(delta[0]*pp**2+2*delta[1]*pp*aa+delta[2]*aa**2+delta[3]*hh**2)*(1+1e-10)
            d0,ca,ell,dm,dc=cb(c,hdr,coordinate(l,r,lo,hi,-1.)-2e-14,
                               coordinate(l,r,lo,hi,1.)+2e-14,delta,dd,(top,l,r))
            err=float(np.max(pe)+ei+pr0.item())
            dp=ln(rp,mass)+rt*err+delta[0]*pp+delta[1]*aa
            dpt=ln(rp,mass*freq**2)+rt*freq[-1]*err+dd[0]*pp+dd[1]*aa+3*modes[-1]*(delta[0]*pp+delta[1]*aa)
            dq=ln(rs[:,ext],mass[ext]/freq[ext]**2)+rt*(prdiv.item()+np.max(ve)/3+np.max(qe))+delta[1]*pp+delta[2]*aa
            dqt=ln(rs,mass)+rt*(prdt.item()+np.max(ve)+freq[-1]*np.max(qe))+dd[1]*pp+dd[2]*aa+3*modes[-1]*(delta[1]*pp+delta[2]*aa)
            vv=delta[3]*hh
            far=r<=top-widths
            energy+=(dp**2/d0)*(1+1e-10)
            if np.any(far):
                if ell<=0: raise ValueError('angular coefficient enclosure')
                energy[far]+=((dq+ca*dp)**2/ell+(vv+lf*dp)**2/(mu*d0))*(1+1e-10)
            rr=(dqt+ca*dpt+dc*dp+vv+lf*dp)*(1+1e-10)
            zero[~far]+=np.sqrt((top-l+pad)/floor)*rt*rr
            free[~far]+=rt*rr
            parts.append([l,r,dm,dc]);rates.append([dp,dq,dpt,dqt,vv])
            l=r
            if r==hi:j+=1
    tip=polynomial[-1,-1,:,0].copy();tip[integrated]=p0
    dp,dpt=true_pad(bank,top,pad,tip,perr,deltafn,reads)
    ep,cp=(2.37,5.97) if n else (5.46,5.12)
    tv=2e4*dp+40*1065**2+1e6*1065+cp*dpt
    energy+=pad*dp**2/floor
    zero+=pad*np.sqrt(pad/floor)*(tv+300+lf*dp)
    free+=pad*(tv+300+lf*dp)
    gfee+=pad*(40*1065**2+300)
    flow=np.full_like(widths,1.06)
    if n:
        for j,t in enumerate(widths):
            early=top-t-pad-1e-12
            integ=(sum(max(0.,r-max(l,early))*dc for l,r,dm,dc in parts)+pad*2e4)*(1+1e-9)+1e-10
            flow[j]=np.exp(integ/2+lf*(t+pad))*(1+1e-8)
    R=(np.sqrt(energy)+flow*zero)*(1+1e-8)+1e-100
    Z=(flow*free+perr+2e-12*np.linalg.norm(tip*np.sqrt(mass)))*(1+1e-8)+1e-100
    total=(port*R+Z)*(1+1e-8)+1e-100
    physical=tip.copy();physical[1:]*=np.sqrt(2.)
    fp=out/f'{side}-wide-pressure-355.npz'
    np.savez_compressed(fp,pressure=physical,order=reads,mode=355,trialSHA=digest(trial_file),
                        gram=gram,gramFee=gfee,allResidual=R,freeTrace=Z,wholePressureRadius=total,
                        thresholds=widths,slabs=parts,prices=rates,angularRange=modes)
    result=dict(side=side,angularRange=[int(modes[0]),int(modes[-1])],originalTrialReused=reuse,trialSHA=digest(trial_file),pressureSHA=digest(fp),panels=len(parts),
      residual=float(R.min()),whole=float(total.min()),freeTrace=Z.tolist(),perThreshold=R.tolist(),
      diagonal=[gram-gfee-R.min()**2-1e-9,gram+gfee+1e-9],gram=gram,gramFee=gfee,
      padP=dp,padThetaP=dpt,tip355=physical[347:364].tolist())
    (out/f'{side}-wide-pressure.json').write_text(json.dumps(result,sort_keys=True))
    print('ONE_TRUE_CONORMAL_PRESSURE',json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('archive','reference','out'):p.add_argument(arg,type=Path)
    p.add_argument('--side',required=True,choices=('south','north'))
    p.add_argument('--reuse-original',action='store_true',help='Use the verified original northern P4 column directly')
    a=p.parse_args();measure(a.archive,a.reference,a.out,a.side,a.reuse_original)
