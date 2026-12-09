"""Evaluate the original three physical observations on zero-turn P2 adjoints by a continuous stress."""
import argparse
import ctypes
import json
import math
from pathlib import Path
import numpy as np
from r607_south_physical_dtn import CollarBank,digest
from r623_corrected_positive_row import (Trial,quadrature,CLIPS,GATES,VALUE_GATES,
    source_grid,geometry,cosgrid)
from r623_remote_positive_trials import CAP,FACE,CUT
from r623_remote_positive_ports import PADS,CUT_ERROR,CUT_TRACE
from r623_remote_equilibrated_residuals import analyse,UP,TINY
from r623_remote_radial_bubbles import loop_rows,value
from r623_zero_turn_observation_trials import Sources,TARGETS

def tested(side,key,models,geometry_path,chosen,lib):
    with np.load(chosen,allow_pickle=False) as z:
        nodes=z['nodes'];ends=z['field'];bub=z['bubbles']
        if str(z['side'])!=side or str(z['target'])!=key:raise ValueError('wrong zero-turn adjoint')
        ids=json.loads(str(z['bankFiles']))
    if not np.array_equal(nodes[[0,-1]],np.sort([CUT[side],FACE[side]])) or not np.all(np.diff(nodes)>0):
        raise ValueError('changed radial support')
    turn=-1 if side=='south' else 0;cut=ends[0 if side=='south' else -1]
    if (ends.shape!=(len(nodes),33) or bub.shape!=(len(nodes)-1,33) or np.any(ends[turn])
        or not np.isfinite(ends).all() or not np.isfinite(bub).all()):raise ValueError('invalid zero-turn field')
    bank=CollarBank(models,nodes[0],nodes[-1])
    if bank.files!=ids:raise ValueError('inconsistent radial bank')
    n=len(nodes);counts=np.full(n,33);starts=33*np.arange(n+1);offset=33*np.arange(n)
    t=Trial(nodes,counts,starts,ends.ravel(),bank,offset,bub.ravel(),lib)
    return t,cut,bank

def certify(side,key,models,geometry_path,chosen,library,out):
    lib=ctypes.CDLL(str(library.resolve()));t,cut,bank=tested(side,key,models,geometry_path,chosen,lib)
    src=Sources(models,side,geometry_path);transfer=src.transfer;nodes=t.nodes;counts=t.counts
    x,w,integ=quadrature();sgn=1 if side=='south' else -1;face=FACE[side]
    rho=1.719 if sgn==1 else 1.399;zeta=1.276 if sgn==1 else 3.043
    reserve=.00275 if sgn==1 else .00277;pad=PADS[side]
    fmin=.402 if sgn==1 else .232;action=1.018 if sgn==1 else 3.683
    bmin=.5506 if sgn==1 else .4723
    mmax=int(max(counts))+708;ns=len(CLIPS)
    nodal=np.zeros((len(nodes),mmax))
    for i in range(len(nodes)-1):
        for j,stress in enumerate(t.node_stress(i,sgn)):
            left,right=nodes[i:i+2];now=left if j==0 else right
            ix=src.breaks.searchsorted(now,side='right' if j==0 else 'left')-1
            if key!='mean':
                lo=max(left,src.breaks[max(0,ix)]);hi=right
                if ix+1<len(src.breaks):hi=min(right,src.breaks[ix+1])
                if not lo<=now<=hi or hi<=lo:raise ValueError('bad one-sided parameter trace')
                fp,_,_=src.at(key,lo,hi,np.array([(now-lo)/(hi-lo)]),mmax)
                stress-=sgn*fp[0]
            nodal[i+j,:len(stress)]+=stress
    nodal[1:-1]*=.5
    i0=0 if sgn==1 else -1
    nodal[i0]=0.;nodal[i0,:len(cut)]=CAP[side]*3*np.arange(len(cut))*cut
    if key=='mean':nodal[i0,0]-=1.
    previous=np.tile(nodal[i0],(ns,1))
    # Budgets per stress choice, root singular switch and source/value switch.
    shape=(ns,len(GATES),len(VALUE_GATES))
    energy=np.zeros(shape+(3,));trace=np.zeros(shape);boundary=np.zeros(shape)
    stats=np.zeros((len(nodes)-1,ns,5))
    stops=face-sgn*np.r_[GATES,VALUE_GATES,.000149,.005997,.06249]
    gates=np.unique(np.r_[stops,4.29,7.11,src.breaks])
    cells=range(len(nodes)-1) if sgn==1 else range(len(nodes)-2,-1,-1)
    for i in cells:
        a,b=nodes[i:i+2];dt=b-a;fft,k,m,h,ha,upper,triangle=t.get(i)
        hn,ht,an,hta,haa=upper;h1,p1,a1=triangle;freq=3*np.arange(m)
        left_node=previous[:,:m].copy()
        overlaps=list(loop_rows(bank,a,b,gates))
        if sgn<0:overlaps.reverse()
        records=[];acc=np.zeros(m);auc=np.zeros(m)
        for l,r,row in overlaps:
            dx=r-l;xx=x if sgn==1 else 1-x
            raw,_,grid=value(bank,row,l,r,xx,fft);hdr=bank.rows[row][0]
            P,A,V=source_grid(fft,h,ha,a,b,l,r,xx,grid,sgn)
            p=analyse(fft,P,m,False);aa=analyse(fft,A,m,True);zz=analyse(fft,V,m,False)
            fp,fv,srcerr=src.at(key,l,r,xx,m)
            p-=sgn*fp;q=zz-aa*freq-fv;cm=2*np.sum(abs(raw),axis=(1,2))*UP+TINY
            qm=cm[3]*h1+freq*(cm[1]*p1+cm[2]*a1)
            pm=cm[0]*p1+cm[1]*a1+srcerr[-1];qm+=srcerr[-1]
            ant=acc+dx*(integ@q)
            ant_e=auc+5e-10*dx*qm+1e-13*abs(acc)+TINY
            acc+=dx*(w@q);auc=(auc+dx*3e-10*qm+3e-14*abs(acc))*1.00000000000008+TINY
            dmax=max(abs(face-l),abs(face-r))+pad
            coeff=geometry(fft,raw,hdr,l,r,side,transfer,dmax<.06249)
            eta=((l-a)+dx*xx)/dt if sgn==1 else ((b-r)+dx*(1-xx))/dt
            records.append((l,r,p,ant,ant_e,pm,cm,eta,coeff,srcerr))
        right_node=left_node+acc
        next_node=i+(1 if sgn==1 else 0)
        for c,first in enumerate(CLIPS):
            if first<m:right_node[c,first:]=nodal[next_node,first:m]
        correction=right_node-left_node-acc
        correction_error=(auc+3e-14*(abs(right_node)+abs(left_node)+abs(acc))+TINY)*UP
        previous[:,:m]=right_node
        for l,r,p,ant,ant_e,pm,cm,eta,coeff,srcerr in records:
            delta,dmin,cmax,ell,drift,derr=coeff
            dmax=max(abs(face-l),abs(face-r))+pad;dx=r-l
            wmin=max(.00970,(1.001 if sgn==1 else 1.592)*math.exp(-1.003*dmax))
            qmin=wmin*bmin/2.105/UP
            gval=math.sqrt(dmax*1.725*4.427*action/qmin)/fmin*UP
            gbase=math.sqrt(17*action/qmin)/fmin*UP
            far=(r<=face-sgn*GATES) if sgn==1 else (l>=face-sgn*GATES)
            if np.any(far) and ell<=0:raise ArithmeticError('missing angular reserve')
            dd,ds,dg,dv=delta;ep,ev,ept,tail,jtail,_=srcerr
            dP=dd*ht+ds*an+ep;dA=ds*ht+dg*an;dV=dv*hn+ev+tail
            deriv=2.72*delta[:3]*np.log((2000+200*cm[:3])/delta[:3])/.00230
            for c,cutoff in enumerate(CLIPS):
                lift=left_node[c]+ant+eta[:,None]*correction[c]
                ge=(ant_e+correction_error[c]+3e-10*pm+3e-13*(abs(left_node[c])+abs(correction[c]))+TINY)*UP
                g=p-lift;g2=np.sqrt(w@np.sum(g*g,axis=1))*UP+np.linalg.norm(ge)*UP+TINY
                gt=np.sqrt(w@np.sum((g*freq)**2,axis=1))*UP+np.linalg.norm(freq*ge)*UP+TINY
                deficit=correction[c]/dt;de=correction_error[c]/dt
                ac=np.zeros(m);ac[1:]=deficit[1:]/freq[1:]
                ace=UP*np.linalg.norm(de[1:]/freq[1:])+TINY
                # For j>0 the value discrepancy -deficit*v equals <(deficit/j)_sin,v_theta>.
                ga=cosgrid(fft,g)
                extra=cosgrid(fft,ac[None,:],True)[0]
                orig=extra-drift*ga
                angle=(math.sqrt(w@np.mean(orig*orig,axis=1))*UP+ace+derr*g2+
                    np.linalg.norm(ge)*np.max(abs(drift))*UP+3e-10*(sum(abs(ac))+np.max(np.sum(abs(g),axis=1))*(1+np.max(abs(drift))))+dA+cmax*dP+TINY)
                rad=(g2+dP)/math.sqrt(dmin)
                val=dV+abs(deficit[0])+de[0]+zeta*(g2+dP)
                stats[i,c,:]+=dx*np.array([g2*g2,rad*rad,angle*angle,val*val,np.linalg.norm(ac)**2])
                for jg,ok in enumerate(far):
                    energy[c,jg,:,0]+=dx*rad**2
                    if ok:
                        energy[c,jg,:,1]+=dx*angle**2/ell
                    else:
                        if dmax>1.0002e-5:raise ArithmeticError('wrong singular switch')
                        da=deriv[0]*ht+deriv[1]*an+dd*hta+ds*haa+ept
                        db=deriv[1]*ht+deriv[2]*an+ds*hta+dg*haa
                        slope=np.linalg.norm(deficit[1:])+np.linalg.norm(de[1:])+db+cmax*(gt+da)+2e4*(g2+dP)
                        trace[c,jg]+=1.2*dx*math.sqrt(dmax/.05)*slope
                        boundary[c,jg]+=1.2*dx*slope
                    use=dmax<=VALUE_GATES
                    energy[c,jg,~use,2]+=dx*val**2/(reserve*dmin)
                    trace[c,jg,use]+=dx*gval*val;boundary[c,jg,use]+=dx*gbase*val
    maxhz=3*np.arange(mmax)
    maxP={'mean':0.,'scaledMetric':1.934144,'frozenCurvature':0.}[key]
    maxV={'mean':0.,'scaledMetric':188.511489,'frozenCurvature':66.}[key]
    for c in range(ns):
        pd=np.linalg.norm(previous[c])*UP+maxP+TINY
        pdt=np.linalg.norm(maxhz*previous[c])*UP+3*maxP/.015+TINY
        derivative=10*pdt+2e4*pd+maxV+zeta*pd
        energy[c,:,:,0]+=pad*pd*pd/.05
        trace[c]+=1.2*pad*math.sqrt(pad/.05)*derivative
        boundary[c]+=1.2*pad*derivative
    kc=np.sqrt(1+(3*np.arange(len(cut)))**2)
    hom=.000034432437 if key=='scaledMetric' and side=='north' else 0.
    fee=((CUT_ERROR[side]+2e-13)*math.sqrt(np.dot(kc,cut*cut))+hom)*UP+TINY
    Eb=(np.sqrt(np.sum(energy,axis=-1))*UP+trace+fee*math.sqrt(CUT_TRACE[side]+8.108405))*UP+TINY
    ei=np.unravel_index(np.argmin(Eb),Eb.shape)
    out.mkdir(parents=True,exist_ok=True)
    dest=out/(side+'-zero-turn-error-'+key+'.npz')
    np.savez_compressed(dest,energyGrid=Eb,cellCosts=stats,nodes=nodes,trialSHA=digest(chosen))
    result=dict(side=side,key=key,trialSHA=digest(chosen),memberSHA=digest(dest),
                energyError=float(Eb[ei]),choice=[int(v) for v in ei],terms=np.sqrt(energy[ei]).tolist(),
                singular=float(trace[ei]),cut=float(fee*math.sqrt(CUT_TRACE[side]+8.108405)))
    dest.with_suffix('.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('CERTIFIED_ZERO_TURN_OBSERVATION',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=('south','north'));p.add_argument('key',choices=TARGETS)
    for n in ('models','geometry_path','chosen','library','out'):p.add_argument(n,type=Path)
    certify(**vars(p.parse_args()))
