"""Equilibrate the complete signed weak flux on the two saved remote positive fields."""
import argparse
import ctypes
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import legvander
from r607_south_physical_dtn import CollarBank, digest
from r607_negative_wave_reference_residual import gauss
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_remote_positive_trials import FACE, CUT, CAP
from r623_remote_positive_ports import real_geometry, PADS, CUT_ERROR, CUT_TRACE, TRIAL, LENGTH as LENS

UP=1.00000002
UP_OF_SUM=1.00000000000008
TINY=1e-110
GATES=np.array([1e-10,1e-9,1e-8,1e-7,1e-6,1e-5])
STRIP=np.array([157.,12.3,36.3,130.])
TAIL=2*STRIP*np.exp(-709*.07158)/(1-np.exp(-.07158))*UP
SPECTRAL=np.array([0,8,47,97,256,355,709,1025,2049,4097,65537])

def analyse(fft,f,m,odd):
    n=fft.n
    x=2*f[:,:n//2].copy();x[:,0]=0. if odd else f[:,0]
    y=fft.grid(x,int(odd))[:,:m]
    if not odd:y+=f[:,n//2,None]*((-1.)**np.arange(m))[None,:]
    y/=n;y[:,1:]*=math.sqrt(2.)
    return y

def qtables():
    x,w=gauss(6)
    L=legvander(2*x-1,6)
    # Antiderivatives of P_j(2x-1) from 0 to each enclosed Gauss node.
    I=np.empty((6,6));I[:,0]=x
    for j in range(1,6):I[:,j]=(L[:,j+1]-L[:,j-1])/(2*(2*j+1))
    M=(I*(2*np.arange(6)+1))@(L[:,:6].T*w)
    if max(np.sum(abs(M),axis=1))>=3:raise ArithmeticError('unstable quadrature')
    return x,w,M

def bound_coeff(cc,hdr,left,right,near,side,transfer):
    a,b=hdr[:2];x=((left-a)+(right-b))/(b-a);rad=(right-left)/(b-a)
    powers=np.array([1.,x,x*x,x**3])
    mid=np.einsum('i,cij->cj',powers,cc)
    err=rad*np.sum(np.arange(4)[None,:,None]*abs(cc),axis=1)+2e-13*np.sum(abs(cc),axis=1)+TINY
    # The trial is compared with the complete 709 signed cubics. For the
    # single turn collar use the determinant identity already paid by R623.
    geom=transfer.copy()
    if near:
        tiny=np.array([4.77e-9,2.54e-9,1.26e-7,.00749] if side=='south' else
                      [4.99e-10,8.06e-10,4.82e-8,.001026])
        geom=np.minimum(geom,tiny)
    delta=(11*np.array(hdr[2:6])+2*TAIL+geom)*UP+TINY
    dmin=max(.05,(-mid[0,0]-err[0,0]-2*np.sum(abs(mid[0,1:])+err[0,1:])-delta[0])/UP-TINY)
    dmax=min(3.212,UP*(abs(mid[0,0])+err[0,0]+2*np.sum(abs(mid[0,1:])+err[0,1:])+delta[0])+TINY)
    smax=min(.451,UP*(abs(mid[1,0])+err[1,0]+2*np.sum(abs(mid[1,1:])+err[1,1:])+delta[1])+TINY)
    c=smax/dmin*UP
    # V_b=2w_b^2 K_b J_b. The signed mean bounds K where positive.
    # Off compact chi the R614 actual raw determinant exceeds 1.718.
    positive=max(0.,(mid[3,0]-err[3,0]-11*hdr[5]-2*TAIL[3])/(2*1.726**2*1.936)-2.2e-9)
    dist=min(abs(FACE[side]-left),abs(FACE[side]-right))
    if max(abs(FACE[side]-left),abs(FACE[side]-right)) < .005998:
        positive=max(positive,(6.4 if side=='south' else .63)*dist/UP)
    wd=.6443 if side=='south' else 1.1245
    det=1.718 if right<4.29 or left>7.11 else min(1.718,wd*positive)
    ell=det/(4.427**3*dmax*UP)-TINY
    if near:ell=max(ell,positive/(36.1*UP)-TINY)
    return delta,dmin,c,ell,geom,((11*np.asarray(hdr[2:6])+2*TAIL)*UP+TINY)

def read_trial(models,trial,geometry):
    with np.load(trial,allow_pickle=False) as z:
        side=str(z['side']);nodes=z['nodes'];starts=z['starts'];counts=z['counts']
        field=z['field'];root=z['rootHeight'];cut=z['outerTrace'];ids=json.loads(str(z['bank']))
    if digest(trial)!=TRIAL[side]:raise ValueError('changed full-domain Ritz field')
    c=0 if side=='south' else len(nodes)-1
    t=len(nodes)-1-c
    if (nodes[t]!=FACE[side] or nodes[c]!=CUT[side] or not np.all(np.diff(nodes)>0)
          or not np.array_equal(np.diff(starts),counts) or
          not np.array_equal(field[starts[t]:starts[t+1]],root) or
          not np.array_equal(field[starts[c]:starts[c+1]],cut)):
        raise ValueError('wrong physical traces')
    bank=CollarBank(models,nodes[0],nodes[-1])
    if len(ids)!=24 or ids!=bank.files or set(ids.values())!=set(BANK_SHA):
        raise ValueError('wrong native bank')
    return side,nodes,starts,counts,field,root,cut,bank,real_geometry(geometry,side)

def certify(models,trial,geometry,library,pref,out):
    side,nodes,starts,counts,field,root,cut,bank,transfer=read_trial(models,trial,geometry)
    old=json.loads(pref.read_text())
    if old['field']!=TRIAL[side]:raise ValueError('changed earlier true energy estimate')
    sign=1 if side=='south' else -1
    face=FACE[side]; zeta=1.276 if side=='south' else 3.043
    reserve=.00275 if side=='south' else .00277
    roots=face-sign*np.r_[GATES,.000149,.005997,.06249]
    gs=np.unique(np.r_[roots,4.29,7.11])
    x,w,A=qtables();lib=ctypes.CDLL(str(library.resolve()));ffts={}
    cap=CAP[side]*3*np.arange(len(cut))*cut
    history=cap.copy();er0=2e-14*abs(cap)+TINY
    # Columns: true radial, angular stress, value; near-turn L1 test cost.
    fees=np.zeros((len(GATES),4)); parts=np.zeros((len(GATES),3,4))
    statistics=np.zeros((len(nodes)-1,10)); stripes=np.zeros((len(SPECTRAL)-1,2))
    locations=range(len(nodes)-1) if sign==1 else range(len(nodes)-2,-1,-1)
    norm=np.linalg.norm
    for ei in locations:
        a,b=nodes[ei:ei+2];k=max(counts[ei],counts[ei+1])
        m=max(k+708,len(history)); n=max(2048,1<<int(2*m+2).bit_length())
        if n not in ffts:ffts[n]=Synthesis(lib,n)
        fft=ffts[n];freq=3*np.arange(m,dtype=float);hk=3*np.arange(k,dtype=float)
        if m>len(history):
            history=np.pad(history,(0,m-len(history)));er0=np.pad(er0,(0,m-len(er0)))
        f=np.zeros((2,k));f[0,:counts[ei]]=field[starts[ei]:starts[ei+1]]
        f[1,:counts[ei+1]]=field[starts[ei+1]:starts[ei+2]]
        ht=(f[1]-f[0])/(b-a); cscale=np.ones(k);cscale[1:]=math.sqrt(2.)
        var=fft.grid(cscale*np.stack((f[0],f[1],ht,-hk*f[0],-hk*f[1])),[0,0,0,1,1])
        sup=np.maximum(abs(f[0]),abs(f[1]))
        h1,ht1,ha1=1.415*UP*np.array([np.sum(sup),np.sum(abs(ht)),np.sum(hk*sup)])+TINY
        h2,ht2,ha2,hta,haa=UP*np.array([norm(sup),norm(ht),norm(hk*sup),norm(hk*ht),norm(hk**2*sup)])+TINY
        internal=bank.starts[(bank.starts>a)&(bank.starts<b)]
        breaks=np.unique(np.r_[a,b,internal,gs[(gs>a)&(gs<b)]])
        overlaps=list(zip(breaks[:-1],breaks[1:]))
        if sign<0:overlaps.reverse()
        cell_mean=np.zeros(m);cell_width=0.;fluct=0.;err_fluct=0.
        for left,right in overlaps:
            width=right-left
            row=max(0,bank.starts.searchsorted(left,side='right')-1);hdr=bank.rows[row][0];l,r=hdr[:2]
            if not l<=left<right<=r:raise ValueError('native interval gap')
            xx=x if sign==1 else 1-x
            alpha=((left-a)+width*xx)/(b-a)
            y=((left-l)+(left-r)+2*width*xx)/(r-l)
            raw=bank.coeff(row)[:,:,:709].copy();cc=raw.copy();cc[:,:,1:]*=2.
            cif=fft.grid(cc,np.broadcast_to([[0],[1],[0],[0]],(4,4)))
            cm=np.sum(abs(cc),axis=(1,2))*UP+TINY
            D,S,G,V=np.einsum('qt,ctn->cqn',np.stack((np.ones_like(y),y,y*y,y**3),axis=1),
                                cif,optimize=True)
            H=(1-alpha[:,None])*var[0]+alpha[:,None]*var[1]
            ha=(1-alpha[:,None])*var[3]+alpha[:,None]*var[4]
            physical=analyse(fft,-sign*(D*var[2]+S*ha),m,False)
            angular=analyse(fft,-(S*var[2]+G*ha),m,True)
            value=analyse(fft,-V*H,m,False)
            source=value-angular*freq
            p=history+width*(A@source)
            rp=physical-p
            pm=cm[0]*ht1+cm[1]*ha1
            qa=cm[1]*ht1+cm[2]*ha1
            va=cm[3]*h1
            qp=va+freq*qa
            er=er0+(6e-10*width*qp+2e-10*pm+1e-13*abs(history))+TINY
            re=norm(er)*UP+TINY
            er0=(er0+width*2e-10*qp+1e-14*abs(history))*UP_OF_SUM+TINY
            history+=width*(w@source)
            avg=w@rp
            rr=lambda v:math.sqrt(max(0.,float(w@np.sum(v*v,axis=1))))*UP+TINY
            rb=rr(rp)+re; rbt=rr(rp*freq)+norm(er*freq)*UP+TINY
            fl=rr(rp-avg)
            if cell_width:
                fl0=norm(avg-cell_mean)
                fluct+=cell_width*width/(cell_width+width)*fl0**2
            cell_mean+=width/(cell_width+width)*(avg-cell_mean)
            cell_width+=width;fluct+=width*fl**2;err_fluct+=width*re**2
            dnear=max(abs(face-left),abs(face-right))
            delta,dmin,c,ell,geo,bankerr=bound_coeff(raw,hdr,left,right,dnear<=.06249,side,transfer)
            dd,ds,dg,dv=delta
            dx=dd*ht2+ds*ha2;dy=ds*ht2+dg*ha2;dz=dv*h2
            radial=(rb+dx)/math.sqrt(dmin)
            ae=dy+c*(rb+dx);ve=dz+zeta*(rb+dx)
            far=(right<=face-sign*GATES) if side=='south' else (left>=face-sign*GATES)
            if np.any(far):
                if ell<=0:raise ArithmeticError(('unresolved positive angular floor',side,left,right,ell))
                ang=ae/math.sqrt(ell); val=ve/math.sqrt(reserve*dmin)
                fees[far,0]+=width*radial**2
                fees[far,1]+=width*ang**2;fees[far,2]+=width*val**2
            near=~far
            if np.any(near):
                if dnear>1.0001e-5:raise ArithmeticError('wrong true turning collar')
                # On the root collar use the R607 complex coefficient boxes
                # on physical |Im theta|=.00230, and the whole signed cubic.
                # Its angular degree is at most 2124 in the physical angle.
                supc=1000+200*cm[:3]
                der=2.72*delta[:3]*np.log(supc/delta[:3])/.00230*UP
                dxt=der[0]*ht2+der[1]*ha2+dd*hta+ds*haa
                dyt=der[1]*ht2+der[2]*ha2+ds*hta+dg*haa
                slope=dyt+c*(rbt+dxt)+2e4*(rb+dx)+ve
                # z(0)=0, advective flow real Jacobian price on width 1.01e-5.
                fees[near,0]+=width*radial**2
                fees[near,3]+=1.2*width*math.sqrt((dnear+PADS[side])/.05)*slope
                statistics[ei,8]+=width*slope
            # Independent upper budgets for the literal cubic stress, time/FFT
            # reconstruction radii of the raw bank, and the actual field change.
            for ic,(dr,ar0,bv0) in enumerate(((rb,0.,0.),
                    (bankerr[0]*ht2+bankerr[1]*ha2,bankerr[1]*ht2+bankerr[2]*ha2,bankerr[3]*h2),
                    (geo[0]*ht2+geo[1]*ha2,geo[1]*ht2+geo[2]*ha2,geo[3]*h2))):
                parts[:,ic,0]+=width*dr**2/dmin
                parts[far,ic,1]+=width*(ar0+c*dr)**2/ell if np.any(far) else 0.
                parts[far,ic,2]+=width*(bv0+zeta*dr)**2/(reserve*dmin)
                if np.any(near):
                    if ic==0:derivative=c*rbt+2e4*rb+zeta*rb
                    else:
                        base=np.maximum(bankerr if ic==1 else geo,1e-100)
                        # Both differences are analytic on this root collar;
                        # the original field and its raw cubic are included.
                        diffder=2.72*base[:3]*np.log((2000+200*cm[:3])/base[:3])/.00230*UP
                        da=diffder[0]*ht2+diffder[1]*ha2+base[0]*hta+base[1]*haa
                        db=diffder[1]*ht2+diffder[2]*ha2+base[1]*hta+base[2]*haa
                        derivative=db+c*da+2e4*dr+bv0+zeta*dr
                    parts[near,ic,3]+=1.2*width*math.sqrt((dnear+PADS[side])/.05)*derivative
            statistics[ei,:6]+=width*np.array([rb**2,dx**2,dy**2,dz**2,re**2,rbt**2])
            for ij,(j0,j1) in enumerate(zip(SPECTRAL[:-1],SPECTRAL[1:])):
                if j0<m:
                    stripes[ij,0]+=width*rr(rp[:,j0:j1])**2
                    stripes[ij,1]+=width*rr(rp[:,j0:j1]*freq[j0:j1])**2
        statistics[ei,6]=cell_width*norm(cell_mean)**2
        statistics[ei,7]=fluct
        statistics[ei,9]=err_fluct
    freq=3*np.arange(len(history),dtype=float);hz=3*np.arange(len(root),dtype=float)
    hn,an,aan=norm(root)*UP,norm(hz*root)*UP,norm(hz**2*root)*UP
    pd=norm(history)*UP+norm(er0)*UP+.451*an+TINY
    pdt=norm(freq*history)*UP+norm(freq*er0)*UP+3e5*an+.451*aan+TINY
    pad=PADS[side]
    # Balance P constantly to the true turn. Its width and every theta mode
    # are retained; the extra value contribution acts on a zero-turn trace.
    at=3e5*an+3*aan+10.*pdt+2e4*pd+66*hn+zeta*pd
    fees[:,0]+=pad*pd**2/.05
    fees[:,3]+=1.2*pad*math.sqrt(pad/.05)*at
    cut2=np.dot(np.sqrt(1+(3*np.arange(len(cut),dtype=float))**2),cut**2)
    cutcost=CUT_ERROR[side]*math.sqrt(cut2)*math.sqrt(CUT_TRACE[side]+8.108405)*UP+TINY
    sums=np.sqrt(fees[:,:3].sum(axis=1))*UP+fees[:,3]*UP+cutcost+TINY
    best=int(np.argmin(sums));new=float(sums[best]*UP)
    u=4/(abs(FACE[side]-(FACE[side]-(1 if side=='south' else -1)*LENS)))
    lengths=abs(FACE[side]-(FACE[side]-(1 if side=='south' else -1)*LENS))
    orders=3*np.arange(355,dtype=float)
    u+=(3*orders**2+66)*(lengths/3+pad)+(1.719 if side=='south' else 1.399)
    green=.501/np.sqrt(1+orders**2)
    joint=UP*(new*math.sqrt(max(u*green))+old['portModelArithmeticAndGeometry'])+TINY
    with np.load(pref.with_suffix('.npz'),allow_pickle=False) as old_ports:
        native=old_ports['native'][:355,1]; previous_center=old_ports['weakPort']
        if not np.array_equal(old_ports['rootHeight'],root):raise ValueError('different prior port')
    rho=1.719 if side=='south' else 1.399
    capmean=.00015 if side=='south' else .00012
    s0=np.sqrt(3*3.632/(2.484*orders[1:]**2+.008))
    jointU=np.r_[.008*(4.672 if side=='south' else 5.75)+capmean,
              3.632/s0+(2.484*orders[1:]**2+.008)*s0/3]
    rowBound=math.sqrt(max(green*(jointU+rho))*
        max(0.,old['exactEnergyUpper']+rho*float(root@root)*UP+TINY))*UP+TINY
    lower_center=(-1 if side=='south' else 1)*native-rho*root[:355]
    gap=norm(np.sqrt(green)*(lower_center-previous_center))
    gaplo=max(0.,gap*(1-2e-11)-TINY)
    direct=min(joint,old['materialPortDualRadius'])*UP+TINY
    mix=float(np.clip(.5+(rowBound**2-direct**2)/(2*max(gap**2,1e-100)),0,1))
    # mix is a represented dyadic, hence an admissible convex combination.
    proposed=(1-mix)*lower_center+mix*previous_center
    val=(1-mix)*rowBound**2+mix*direct**2
    mixed=math.sqrt(max(0.,val*(1+1e-12)-mix*(1-mix)*gaplo**2*(1-1e-12))+TINY)*UP
    mixed+=2e-13*(norm(np.sqrt(green)*lower_center)+norm(np.sqrt(green)*previous_center))+TINY
    result=dict(side=side,trialSHA=TRIAL[side],equilibratedEnergyRadius=new,
        priorEnergyRadius=old['zeroTurnEnergyRadius'],jointAtKnownSignedCenter=joint,
        separateMaterialCone=rowBound,distanceOfKnownCenters=gap,combinedPortRadius=mixed,combinedFraction=mix,
        independentBudgets_Reference_Bank_Physical=(np.sqrt(parts[best,:,:3].sum(axis=1))+parts[best,:,3]).tolist(),
        bestThreshold=GATES[best],cutModelCost=cutcost,energyComponents=np.sqrt(fees[best,:3]).tolist(),
        nearTurnAbsolute=fees[best,3],referenceFluxRMS=float(np.sqrt(statistics[:,0].sum())),
        referenceMeanPart=float(np.sqrt(statistics[:,6].sum())),referenceVariationPart=float(np.sqrt(statistics[:,7].sum())),
        modelChangesRMS=np.sqrt(statistics[:,1:4].sum(axis=0)).tolist(),referenceNumerics=float(np.sqrt(statistics[:,4].sum())),
        allRadialIntervals=len(nodes)-1,allAngularModes=len(history))
    out.mkdir(parents=True,exist_ok=True);target=out/(side+'-balanced-remote-residual.npz')
    np.savez_compressed(target,nodes=nodes,perCell=statistics,frequencyCuts=SPECTRAL,byFrequency=stripes,
        independentPriceComponents=parts,mixedWeakPort=proposed,mixedPortRadius=mixed,
        lowerFormCenter=lower_center,knownWeakPort=previous_center,centerPressure=history,roundPerMode=er0,energyComponents=fees,thresholds=GATES,
        energyRadius=sums,cutError=cutcost,trialSHA=TRIAL[side])
    result['memberSHA']=digest(target)
    target.with_suffix('.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('EQUILIBRATED_COMPLETE_REMOTE',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for s in ('models','trial','geometry','library','pref','out'):ap.add_argument(s,type=Path)
    certify(**vars(ap.parse_args()))
