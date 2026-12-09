"""Equilibrate the original 709-mode form on recovered meridian fields and test both genuine polar maps."""
import argparse
import ctypes
import json
import math
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_corrected_positive_row import cosgrid,geometry
from r623_remote_equilibrated_residuals import analyse
from r623_remote_radial_bubbles import loop_rows,value
from r623_remote_positive_ports import CUT_TRACE,CUT_ERROR,PADS,real_geometry
from r623_remote_positive_trials import CUT,CAP,FACE
from r623_zero_turn_physical_pairings import Primal
from r623_correlated_material_tests import UP,SMALL
from r623_positive_material_fields import J,Material,quadrature,trial_interval

CLIPS=(8,97,355,1064)
GATES=np.array((1e-9,1e-7,1e-5))
VALUE=np.array((0.,.01,.25,8.))
M=1063
HZ=3*np.arange(M)

def norm(v):return np.linalg.norm(v)*UP+SMALL

def half(v):return math.sqrt(float(np.dot(v*v,np.sqrt(1+9*np.arange(len(v))**2))))*UP+SMALL

def certify(side,ray,fields,models,geometry_dir,base,remote,incident,library,out):
    mat=Material(side,fields,ray);sgn=1 if side=='south' else -1
    a,b=sorted((CUT[side],FACE[side]));bank=CollarBank(models,a,b)
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('changed original coefficient bank')
    lib=ctypes.CDLL(str(library.resolve()))
    fft=Synthesis(lib,4096)
    exact=real_geometry(geometry_dir,side)
    high=[Primal(side,near,models,geometry_dir,base,extra) for near,extra in ((True,incident),(False,remote))]
    direction=('F','R') if side=='south' else ('R','F')
    x,w,I=quadrature();nodes=mat.nodes;face=FACE[side];pad=PADS[side]
    zeta,fmin,act,bmin,reserve=(1.276,.402,1.018,.5506,.00275) if sgn==1 else (3.043,.232,3.683,.4723,.00277)
    gates=np.unique(np.r_[4.29,7.11,face-sgn*np.r_[GATES,VALUE,.000149,.005997,.06249],high[0].nodes,high[1].nodes])
    nt=len(nodes);ns=len(CLIPS);nodal=np.zeros((nt,M))
    for i in range(nt-1):
        nodal[i]+=mat.flux(i,0,bank,fft,sgn);nodal[i+1]+=mat.flux(i,1,bank,fft,sgn)
    nodal[1:-1]*=.5;cidx=0 if sgn==1 else -1;cedge=0 if sgn==1 else 1
    cut=mat.at(0 if sgn==1 else nt-2,cedge)[0][0]
    # A chosen binary64 nodal pressure is an admissible exact comparison
    # polynomial; bounding the initial model Tcut*x includes evaluation error.
    nodal[cidx]=0.;nodal[cidx,:355]=CAP[side]*J*cut
    previous=np.tile(nodal[cidx],(ns,1))
    shape=(ns,len(GATES),len(VALUE));energy=np.zeros(shape+(3,));singular=np.zeros(shape)
    center=np.zeros(2);geomfee=np.zeros(2);arith=np.zeros(2);absform=np.zeros(2)
    other=Material(side,fields,'forward-minus-reverse') if ray=='half-forward-plus-reverse' else None
    selfCenter=[];selfGeom=0.;selfRound=0.;count=0
    crossCenter=[];crossGeom=0.;crossRound=0.
    for i in (range(nt-1) if sgn==1 else range(nt-2,-1,-1)):
        l0,r0=nodes[i:i+2];h=r0-l0
        parts=[*loop_rows(bank,l0,r0,gates)]
        if sgn<0:parts.reverse()
        old=previous.copy();acc=np.zeros(M);accr=np.zeros(M);intervals=[]
        for l,r,j in parts:
            dx=r-l;X=x if sgn==1 else 1-x;hdr=bank.rows[j][0]
            raw,_,grid=value(bank,j,l,r,X,fft);D,S,G,V=grid
            Pg,Ag,Vg,n,sm,heights=trial_interval(mat,l,r,X,fft,grid)
            field,der,ang,derang,ang2,ev,et,ea=n
            p=analyse(fft,sgn*Pg,M,False);az=analyse(fft,Ag,M,True);vv=analyse(fft,Vg,M,False)
            q=vv-HZ*az
            cm=2*abs(raw).sum(axis=(1,2))*UP+SMALL
            v1,p1,a1=sm
            pm=cm[0]*p1+cm[1]*a1
            qm=cm[3]*v1+HZ*(cm[1]*p1+cm[2]*a1)
            # P6 shape combinations, deterministic FFT and restricted cubic evaluation.
            ep=cm[0]*et+cm[1]*ea
            eq=cm[3]*ev+HZ*(cm[1]*et+cm[2]*ea)
            per=5e-10*pm+ep+SMALL;qer=7e-10*qm+eq+SMALL
            ant=acc+dx*(I@q)
            er=accr+3*dx*qer+1e-13*abs(acc)+SMALL
            acc+=dx*(w@q);accr=(accr+dx*qer+3e-14*abs(acc))*1.00000000000008+SMALL
            dm=max(abs(face-l),abs(face-r))+pad
            delta,dmin,cmax,ell,drift,derr=geometry(fft,raw,hdr,l,r,side,exact,dm<.06249)
            eta=((l-l0)+dx*X)/h if sgn==1 else ((r0-r)+dx*(1-X))/h
            intervals.append((l,r,dm,p,per,ant,er,eta,n,cm,delta,dmin,cmax,ell,drift,derr))
            dd,ds,dg,dv=delta
            pt0,at0,h0=heights
            selfCenter.append(dx*float(w@np.mean(Pg*pt0+Ag*at0+Vg*h0,axis=1)))
            selfGeom+=dx*(dd*der**2+2*ds*der*ang+dg*ang**2+dv*field**2)
            selfRound+=dx*(2*(cm[0]*der+cm[1]*ang)*et+2*(cm[1]*der+cm[2]*ang)*ea+2*cm[3]*field*ev
                    +7e-10*(cm[0]*p1**2+2*cm[1]*p1*a1+cm[2]*a1**2+cm[3]*v1**2))+SMALL
            if other is not None:
                hv,hp,nq,sq=other.sample(l,r,X)
                fq,tq,aq,_,_,eqv,eqt,eqa=nq;vq1,pq1,aq1=sq
                qh=cosgrid(fft,hv);qt=cosgrid(fft,hp);qa=cosgrid(fft,-hv*J,True)
                crossCenter.append(dx*float(w@np.mean(Pg*qt+Ag*qa+Vg*qh,axis=1)))
                crossGeom+=dx*(dd*der*tq+ds*(der*aq+ang*tq)+dg*ang*aq+dv*field*fq)
                fper=et*tq+eqt*der;faer=ea*aq+eqa*ang;fver=ev*fq+eqv*field
                fser=et*aq+eqa*der+ea*tq+eqt*ang
                crossRound+=dx*(cm[0]*fper+cm[1]*fser+cm[2]*faer+cm[3]*fver
                    +7e-10*(cm[0]*p1*pq1+cm[1]*(p1*aq1+a1*pq1)+cm[2]*a1*aq1+cm[3]*v1*vq1))+SMALL
            for k,H in enumerate(high):
                ans=H.evaluate(l,r,X)
                if ans is None:continue
                f,pt,vm,tm,fe,pe=ans;freq=3*np.arange(len(vm));u=min(len(vm),M)
                integrand=(sgn*p[:,:u]*pt[:,:u]+q[:,:u]*f[:,:u]).sum(axis=1)
                # Accumulate the full physical positive bilinear form, retaining native sign.
                center[k]+=dx*float(w@integrand)
                v0,t0,a0=norm(vm),norm(tm),norm(freq*vm)
                ve,te,ae=norm(fe),norm(pe),norm(freq*fe)
                numerator=(cm[0]*der+cm[1]*ang)*t0+(cm[1]*der+cm[2]*ang)*a0+cm[3]*field*v0
                geomfee[k]+=dx*(dd*der*t0+ds*(der*a0+ang*t0)+dg*ang*a0+dv*field*v0)
                arith[k]+=dx*((cm[0]*et+cm[1]*ea)*t0+(cm[1]*et+cm[2]*ea)*a0+cm[3]*ev*v0
                              +(cm[0]*der+cm[1]*ang)*te+(cm[1]*der+cm[2]*ang)*ae+cm[3]*field*ve)
                # For the two analysed angular derivatives the known cosine products
                # are paired separately, so the roundoff on the high angular
                # input is priced with its true derivative norm.
                mag=pm*sum(tm)+(cm[1]*p1+cm[2]*a1)*sum(freq*vm)+cm[3]*v1*sum(vm)
                absform[k]+=dx*(numerator+mag)+SMALL
            count+=1
        next_i=i+(1 if sgn==1 else 0);end=old+acc
        for c,k in enumerate(CLIPS):end[c,k:]=nodal[next_i,k:]
        correction=end-old-acc
        ce=(accr+3e-14*(abs(end)+abs(old)+abs(acc)))*UP+SMALL
        previous=end
        for l,r,dm,p,per,ant,er,eta,n,cm,delta,dmin,cmax,ell,drift,derr in intervals:
            dx=r-l;field,der,ang,derang,ang2,ev,et,ea=n;dd,ds,dg,dv=delta
            wal=max(.00970,(1.001 if sgn==1 else 1.592)*math.exp(-1.003*dm))
            qmin=wal*bmin/2.105/UP
            gval=math.sqrt(dm*1.725*4.427*act/qmin)/fmin*UP
            far=(r<=face-sgn*GATES) if sgn==1 else (l>=face-sgn*GATES)
            if any(far) and ell<=0:raise ValueError('positive angular reserve')
            dp=dd*der+ds*ang;da=ds*der+dg*ang;dz=dv*field
            # The original real-to-complex angular derivative estimate on the .00230 band.
            ad=2.72*delta[:3]*np.log((2000+200*cm[:3])/delta[:3])/.00230
            for c in range(ns):
                gap=p-(old[c]+ant+eta[:,None]*correction[c])
                ge=(er+ce[c]+per+3e-13*(abs(old[c])+abs(correction[c])))*UP+SMALL
                g2=math.sqrt(float(w@np.sum(gap*gap,axis=1)))*UP+norm(ge)
                gt=math.sqrt(float(w@np.sum((gap*HZ)**2,axis=1)))*UP+norm(ge*HZ)
                deficit=correction[c]/h;de=ce[c]/h
                ac=np.zeros(M);ac[1:]=deficit[1:]/HZ[1:]
                ae=norm(de[1:]/HZ[1:])
                z=cosgrid(fft,ac[None,:],True)[0]-drift*cosgrid(fft,gap)
                actual=(math.sqrt(float(w@np.mean(z*z,axis=1)))*UP+ae+derr*g2+
                        norm(ge)*np.max(abs(drift))+3e-10*(sum(abs(ac))+np.max(abs(gap).sum(axis=1))*(1+np.max(abs(drift))))+da+cmax*dp+SMALL)
                rr=(g2+dp)/math.sqrt(dmin);val=dz+abs(deficit[0])+de[0]+zeta*(g2+dp)
                for t,ok in enumerate(far):
                    energy[c,t,:,0]+=dx*rr**2
                    if ok:energy[c,t,:,1]+=dx*actual**2/ell
                    else:
                        if dm>1.0002e-5:raise ValueError('uncovered turn shoulder')
                        ep=ad[0]*der+ad[1]*ang+dd*derang+ds*ang2
                        ea=ad[1]*der+ad[2]*ang+ds*derang+dg*ang2
                        slope=norm(deficit[1:])+norm(de[1:])+ea+cmax*(gt+ep)+2e4*(g2+dp)
                        singular[c,t]+=1.2*dx*math.sqrt(dm/.05)*slope
                    use=dm<=VALUE
                    energy[c,t,~use,2]+=dx*val**2/(reserve*dmin)
                    singular[c,t,use]+=dx*gval*val
    # Continue the actual P6 trial to the unknown physical turning latitude.
    field,der,ang,derang,ang2,*_=mat.root_bounds()
    for c in range(ns):
        pd=norm(previous[c])+3.212*der+.451*ang
        pdt=norm(HZ*previous[c])+3e5*(der+ang)+3.212*derang+.451*ang2
        force=3e5*(der+ang)+.451*derang+3*ang2+10*pdt+2e4*pd+66*field+zeta*pd
        energy[c,:,:,0]+=pad*pd**2/.05
        singular[c]+=1.2*pad*math.sqrt(pad/.05)*force
    ni=0 if sgn==1 else nt-2
    extra_cut=mat.select(*nodes[ni:ni+2])[6]
    # index six is the coefficientwise height evaluation error of the P6 trial.
    cuterr=(CUT_ERROR[side]+2e-13)*(half(cut)+half(extra_cut))+3.212*half(extra_cut)
    Eb=(np.sqrt(np.sum(energy,axis=-1))*UP+singular+cuterr*math.sqrt(CUT_TRACE[side]+8.108405))*UP+SMALL
    choice=np.unravel_index(np.argmin(Eb),Eb.shape);dual=float(Eb[choice])
    selfPolar=CAP[side]*np.dot(J*cut,cut)
    selfMid=math.fsum(selfCenter)+selfPolar
    selfCap=CUT_ERROR[side]*(half(cut)+half(extra_cut))**2+3*half(extra_cut)*(half(cut)+half(extra_cut))
    selfPad=pad*(3.212*der**2+2*.451*der*ang+3*ang**2+66*field**2)
    selfErr=(selfGeom+selfRound+selfCap+selfPad+2e-12*(abs(selfMid)+abs(selfPolar)))*UP+SMALL
    record={}
    for k,H in enumerate(high):
        L=min(len(cut),len(H.cut))
        polar=CAP[side]*np.dot(J[:L]*cut[:L],H.cut[:L]);center[k]+=polar
        polarErr=((CUT_ERROR[side]+2e-13)*(half(cut)+half(extra_cut))+3.212*half(extra_cut))*half(H.cut)
        hz=3*np.arange(len(H.root))
        padfee=pad*(.451*der*norm(hz*H.root)+3*ang*norm(hz*H.root)+66*field*norm(H.root))
        rform=(geomfee[k]+arith[k]+7e-10*absform[k]+polarErr+padfee+4e-12*(abs(polar)+abs(center[k])))*UP+SMALL
        rec=dict(center=float(center[k]),modelError=float(rform),geometry=float(geomfee[k]*UP+SMALL),
                 rounding=float(arith[k]+7e-10*absform[k]),cut=float(polarErr),pad=float(padfee),
                 highEnergyError=H.energy,lowEnergyError=dual,dualProduct=float(dual*H.energy*UP+SMALL))
        rec['radius']=(rec['modelError']+rec['dualProduct'])*UP+SMALL
        record[direction[k]]=rec
    out.mkdir(parents=True,exist_ok=True)
    final=dict(side=side,ray=ray,weights=mat.w.tolist(),fieldMembers=mat.ref,
               lowPhysicalSelf=dict(center=selfMid,radius=selfErr,pad=selfPad,cap=selfCap,coefficient=selfGeom,rounding=selfRound),
               pieces=count,rieszChoices=Eb.tolist(),energyError=dual,components=np.sqrt(energy[choice]).tolist(),
               directCut=cuterr*math.sqrt(CUT_TRACE[side]+8.108405),turnAndValue=float(singular[choice]),pairings=record)
    if other is not None:
        cut2=other.at(ni,cedge)[0][0];err2=other.select(*nodes[ni:ni+2])[6]
        fq,tq,aq,*_=other.root_bounds()
        polar2=CAP[side]*np.dot(J*cut,cut2);central=math.fsum(crossCenter)+polar2
        cap2=CUT_ERROR[side]*(half(cut)+half(extra_cut))*(half(cut2)+half(err2))
        cap2+=3*(half(extra_cut)*(half(cut2)+half(err2))+half(err2)*(half(cut)+half(extra_cut)))
        pad2=pad*(3.212*der*tq+.451*(der*aq+ang*tq)+3*ang*aq+66*field*fq)
        r2=(crossGeom+crossRound+cap2+pad2+2e-12*(abs(central)+abs(polar2)))*UP+SMALL
        final['lowPhysicalCross']=dict(center=central,radius=r2,pad=pad2,cap=cap2,coefficient=crossGeom,rounding=crossRound)
    dest=out/(side+'-'+ray+'-positive-material-observations.json')
    dest.write_text(json.dumps(final,sort_keys=True)+'\n')
    print('BOTH_POSITIVE_FIELDS_ON_A_MATERIAL_TRACE',json.dumps(final,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=['south','north']);p.add_argument('ray')
    for n in ('fields','models','geometry_dir','base','remote','incident','library','out'):p.add_argument(n,type=Path)
    certify(**vars(p.parse_args()))
