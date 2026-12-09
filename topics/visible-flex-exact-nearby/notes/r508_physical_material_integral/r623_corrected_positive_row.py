"""Certify the full physical port using a continuous, frequency-dependent pressure and a fixed P2 height."""
import argparse
import ctypes
import json
import math
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import legvander
from r607_negative_wave_reference_residual import gauss
from r607_south_physical_dtn import digest
from r623_adaptive_reference_residual import Synthesis
from r623_remote_positive_trials import CAP,FACE
from r623_remote_positive_ports import PADS,CUT_ERROR,CUT_TRACE,TRIAL
from r623_remote_equilibrated_residuals import analyse,bound_coeff,read_trial,UP,TINY
from r623_remote_radial_bubbles import loop_rows,value

GATES=np.array([1e-9,1e-7,1e-5])
VALUE_GATES=np.array([0.,.001,.01,.0625,.25,8.])
CLIPS=np.array([8,97,355,100000])
KDRIFT=32

def quadrature():
    x,w=gauss(10);L=legvander(2*x-1,10)
    prim=np.empty((10,10));prim[:,0]=x
    for j in range(1,10):prim[:,j]=(L[:,j+1]-L[:,j-1])/(4*j+2)
    A=(prim*(2*np.arange(10)+1))@(L[:,:10].T*w)
    if np.max(np.sum(abs(A),axis=1))>=3:raise ValueError('wrong Gauss integral')
    return x,w,A

def cosgrid(fft,mat,odd=False):
    a=np.array(mat,copy=True)
    a[...,1:]*=math.sqrt(2.)
    return fft.grid(a,int(odd))

class Trial:
    def __init__(self,nodes,counts,starts,field,bank,offset,bubbles,lib):
        self.nodes,self.counts,self.starts,self.field=nodes,counts,starts,field
        self.bank,self.offset,self.bubbles,self.lib=bank,offset,bubbles,lib
        self.ffts={}
    def get(self,i):
        cnt=self.counts;st=self.starts;g=self.field;L=self.nodes[i+1]-self.nodes[i]
        k=max(cnt[i],cnt[i+1]);m=k+708
        n=max(2048,1<<int(2*(m+KDRIFT)+2).bit_length())
        if n not in self.ffts:self.ffts[n]=Synthesis(self.lib,n)
        fft=self.ffts[n];hz=3*np.arange(k,dtype=float)
        f=np.zeros((3,k));f[0,:cnt[i]]=g[st[i]:st[i+1]]
        f[1,:cnt[i+1]]=g[st[i+1]:st[i+2]]
        f[2]=self.bubbles[self.offset[i]:self.offset[i+1]]
        a=cosgrid(fft,f);at=cosgrid(fft,-f*hz,True)
        ht=(f[1]-f[0])/L
        sup=np.max(abs(f[:2]),axis=0)+abs(f[2])
        sp=abs(ht)+4*abs(f[2])/L
        upper=UP*np.array([np.linalg.norm(sup),np.linalg.norm(sp),np.linalg.norm(hz*sup),
                           np.linalg.norm(hz*sp),np.linalg.norm(hz**2*sup)])+TINY
        triangle=1.415*UP*np.array([sum(sup),sum(sp),sum(hz*sup)])+TINY
        return fft,k,m,a,at,upper,triangle
    def node_stress(self,i,sgn):
        a,b=self.nodes[i:i+2];L=b-a
        fft,k,m,h,ha,_,_=self.get(i);res=[]
        for tau,j,x in [(a,0,0.),(b,1,1.)]:
            it=self.bank.starts.searchsorted(tau,side='right' if j==0 else 'left')-1
            it=max(0,min(it,len(self.bank.rows)-1))
            hc=self.bank.rows[it][0];y=((tau-hc[0])+(tau-hc[1]))/(hc[1]-hc[0])
            raw=self.bank.coeff(it)[:2,:,:709]
            c=np.einsum('q,cqj->cj',[1.,y,y*y,y**3],raw);c[:,1:]*=2.
            D,S=fft.grid(c,[0,1])
            pt=(h[1]-h[0]+4*(1-2*x)*h[2])/L
            res.append(analyse(fft,(-sgn*(D*pt+S*ha[j]))[None,:],m,False)[0])
        return res

def source_grid(fft,H,Ha,a,b,l,r,x,model,sgn):
    dt=b-a;y=((l-a)+(r-l)*x)/dt
    c=y[:,None];shape=4*c*(1-c)
    h=(1-c)*H[0]+c*H[1]+shape*H[2];ha=(1-c)*Ha[0]+c*Ha[1]+shape*Ha[2]
    ht=(H[1]-H[0]+4*(1-2*c)*H[2])/dt
    D,S,G,V=model
    return -sgn*(D*ht+S*ha),-(S*ht+G*ha),-V*h

def geometry(fft,raw,hdr,l,r,side,geom,near):
    delta,dmin,cmax,ell,_,_=bound_coeff(raw,hdr,l,r,near,side,geom)
    a,b=hdr[:2];xm=((l-a)+(r-b))/(b-a);rad=(r-l)/(b-a)
    hm=np.einsum('q,cqj->cj',[1.,xm,xm*xm,xm**3],raw[:3])
    hm[:,1:]*=2.
    d,s,gg=fft.grid(hm,[0,1,0]);freq=np.arange(709)
    dr=2*rad*np.sum(abs(raw[:3])*np.arange(4)[None,:,None],axis=(1,2))
    er=(delta[:3]+dr+2e-10*np.sum(abs(raw[:3]),axis=(1,2))+
        (3.142/fft.n)*np.sum(abs(hm)*freq,axis=1))*UP+TINY
    floor=np.maximum(dmin,-d-er[0]);dmin=max(dmin,float(np.min(floor))/UP)
    cmax=min(cmax,float(np.max((abs(s)+er[1])/floor))*UP)
    schur=-gg-er[2]-(abs(s)+er[1])**2/floor*UP
    ell=max(ell,float(np.min(schur))-3e-12*(1+np.max(abs(gg))))
    # Pick any finite odd multiplier. Bound its error on every entire angle arc.
    c0=np.where(-d>.02,s/d,0.)*(1 if side=='south' else -1)
    cc=analyse(fft,c0[None,:],KDRIFT+1,True)[0]
    ctrue=cosgrid(fft,cc[None,:],True)[0]
    ctheta=1.415*np.dot(3*np.arange(len(cc)),abs(cc))*UP+TINY
    theta=3.142/(3*fft.n)
    diff=np.max((abs((1 if side=='south' else -1)*s-d*ctrue)+er[1]+
                  er[0]*abs(ctrue))/floor)+ctheta*theta
    err=(float(diff)+3e-10*sum(abs(cc)))*UP+TINY
    return delta,dmin,cmax,ell,ctrue,err

def prices(models,trial,geometry_path,library,bubble,prior,out):
    side,nodes,starts,counts,field,root,cut,bank,transfer=read_trial(models,trial,geometry_path)
    with np.load(bubble,allow_pickle=False) as b:
        if not np.array_equal(b['nodes'],nodes) or str(b['trialSHA'])!=TRIAL[side]:raise ValueError('wrong P2 base')
        off=b['offsets'];bc=b['bubbles']
        if 'updatedField' in b:
            field=b['updatedField'];turnnode=0 if side=='north' else len(nodes)-1
            outer=len(nodes)-1-turnnode
            if (field.shape!=(starts[-1],) or not np.isfinite(field).all()
                    or not np.array_equal(field[starts[turnnode]:starts[turnnode+1]],root)):
                raise ValueError('new nodal field changed the turning datum')
            cut=field[starts[outer]:starts[outer+1]]

    if str(prior.name)!=side+'-complete-remote-ports.npz':raise ValueError('wrong prior port file')
    if not np.array_equal(np.diff(off),np.maximum(counts[:-1],counts[1:])) or not np.isfinite(bc).all():
        raise ValueError('invalid finite enrichment')
    t=Trial(nodes,counts,starts,field,bank,off,bc,ctypes.CDLL(str(library.resolve())))
    x,w,integ=quadrature();sgn=1 if side=='south' else -1;face=FACE[side]
    rho=1.719 if sgn==1 else 1.399;zeta=1.276 if sgn==1 else 3.043
    reserve=.00275 if sgn==1 else .00277;pad=PADS[side]
    fmin=.402 if sgn==1 else .232;action=1.018 if sgn==1 else 3.683
    bmin=.5506 if sgn==1 else .4723
    mmax=int(max(counts))+708;ns=len(CLIPS)
    nodal=np.zeros((len(nodes),mmax))
    for i in range(len(nodes)-1):
        for j,stress in enumerate(t.node_stress(i,sgn)):
            nodal[i+j,:len(stress)]+=stress
    nodal[1:-1]*=.5
    i0=0 if sgn==1 else -1
    nodal[i0]=0.;nodal[i0,:len(cut)]=CAP[side]*3*np.arange(len(cut))*cut
    previous=np.tile(nodal[i0],(ns,1))
    # Budgets per stress choice, root singular switch and source/value switch.
    shape=(ns,len(GATES),len(VALUE_GATES))
    energy=np.zeros(shape+(3,));trace=np.zeros(shape);boundary=np.zeros(shape)
    stats=np.zeros((len(nodes)-1,ns,5))
    stops=face-sgn*np.r_[GATES,VALUE_GATES,.000149,.005997,.06249]
    gates=np.unique(np.r_[stops,4.29,7.11])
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
            q=zz-aa*freq;cm=2*np.sum(abs(raw),axis=(1,2))*UP+TINY
            qm=cm[3]*h1+freq*(cm[1]*p1+cm[2]*a1)
            pm=cm[0]*p1+cm[1]*a1
            ant=acc+dx*(integ@q)
            ant_e=auc+5e-10*dx*qm+1e-13*abs(acc)+TINY
            acc+=dx*(w@q);auc=(auc+dx*3e-10*qm+3e-14*abs(acc))*1.00000000000008+TINY
            dmax=max(abs(face-l),abs(face-r))+pad
            coeff=geometry(fft,raw,hdr,l,r,side,transfer,dmax<.06249)
            eta=((l-a)+dx*xx)/dt if sgn==1 else ((b-r)+dx*(1-xx))/dt
            records.append((l,r,p,ant,ant_e,pm,cm,eta,coeff))
        right_node=left_node+acc
        next_node=i+(1 if sgn==1 else 0)
        for c,first in enumerate(CLIPS):
            if first<m:right_node[c,first:]=nodal[next_node,first:m]
        correction=right_node-left_node-acc
        correction_error=(auc+3e-14*(abs(right_node)+abs(left_node)+abs(acc))+TINY)*UP
        previous[:,:m]=right_node
        for l,r,p,ant,ant_e,pm,cm,eta,coeff in records:
            delta,dmin,cmax,ell,drift,derr=coeff
            dmax=max(abs(face-l),abs(face-r))+pad;dx=r-l
            wmin=max(.00970,(1.001 if sgn==1 else 1.592)*math.exp(-1.003*dmax))
            qmin=wmin*bmin/2.105/UP
            gval=math.sqrt(dmax*1.725*4.427*action/qmin)/fmin*UP
            gbase=math.sqrt(17*action/qmin)/fmin*UP
            far=(r<=face-sgn*GATES) if sgn==1 else (l>=face-sgn*GATES)
            if np.any(far) and ell<=0:raise ArithmeticError('missing angular reserve')
            dd,ds,dg,dv=delta;dP=dd*ht+ds*an;dA=ds*ht+dg*an;dV=dv*hn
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
                        da=deriv[0]*ht+deriv[1]*an+dd*hta+ds*haa
                        db=deriv[1]*ht+deriv[2]*an+ds*hta+dg*haa
                        slope=np.linalg.norm(deficit[1:])+np.linalg.norm(de[1:])+db+cmax*(gt+da)+2e4*(g2+dP)
                        trace[c,jg]+=1.2*dx*math.sqrt(dmax/.05)*slope
                        boundary[c,jg]+=1.2*dx*slope
                    use=dmax<=VALUE_GATES
                    energy[c,jg,~use,2]+=dx*val**2/(reserve*dmin)
                    trace[c,jg,use]+=dx*gval*val;boundary[c,jg,use]+=dx*gbase*val
    maxhz=3*np.arange(mmax)
    hp=3*np.arange(len(root));rn=np.linalg.norm(root)*UP
    an=np.linalg.norm(hp*root)*UP;aan=np.linalg.norm(hp**2*root)*UP
    for c in range(ns):
        pd=np.linalg.norm(previous[c])*UP+.451*an+TINY
        pdt=np.linalg.norm(maxhz*previous[c])*UP+3e5*an+.451*aan+TINY
        derivative=3e5*an+3*aan+10*pdt+2e4*pd+66*rn+zeta*pd
        energy[c,:,:,0]+=pad*pd*pd/.05
        trace[c]+=1.2*pad*math.sqrt(pad/.05)*derivative
        boundary[c]+=1.2*pad*derivative
    j=3*np.arange(355);green=.501/np.sqrt(1+j*j)
    length=abs(face-(0. if sgn==1 else 11.969690529955187))+pad
    eps=CUT_ERROR[side]
    ll=np.sqrt(3*3.632/(2.484*j[1:]**2+.008))
    U=np.r_[.008*length+eps,3.632/ll+(2.484*j[1:]**2+.008)*ll/3]+rho
    admitted=math.sqrt(max(U*green))*UP
    kcut=np.sqrt(1+(3*np.arange(len(cut)))**2)
    cutcost=UP*((eps+2e-13)*math.sqrt(np.dot(kcut,cut*cut))+TINY)
    Ebound=(np.sqrt(np.sum(energy,axis=-1))*UP+trace+cutcost*math.sqrt(CUT_TRACE[side]+8.108405))*UP+TINY
    rowbound=(admitted*Ebound+math.sqrt(green[0])*(boundary+cutcost))*UP+TINY
    ei=np.unravel_index(np.argmin(Ebound),Ebound.shape);ri=np.unravel_index(np.argmin(rowbound),rowbound.shape)
    with np.load(prior,allow_pickle=False) as z:
        if str(z['trialSHA'])!=TRIAL[side] or not np.array_equal(z['rootHeight'],root):
            raise ValueError('unmatched full native conormal')
        native=z['native'][:355,1].copy()
    # Each represented nodal stress is admissible as a comparison. Charge final addition.
    port=previous[ri[0],:355]+(-1 if sgn==1 else 1)*native
    rounding=2e-13*(np.linalg.norm(np.sqrt(green)*native)+np.linalg.norm(np.sqrt(green)*port))+TINY
    out.mkdir(parents=True,exist_ok=True);dest=out/(side+'-corrected-physical-row.npz')
    np.savez_compressed(dest,signedWeakPort=port,fullCanonicalStress=previous[ri[0]],energyGrid=Ebound,
       portGrid=rowbound,cellCosts=stats,thresholds=GATES,valueLimits=VALUE_GATES,
       frequencyChanges=CLIPS,nodes=nodes,rootHeight=root)
    receipt=dict(side=side,bubbleSHA=digest(bubble),memberSHA=digest(dest),energyError=Ebound[ei],
       physicalRowError=rowbound[ri]+rounding,energyChoice=[int(k) for k in ei],rowChoice=[int(k) for k in ri],
       energyComponents=np.sqrt(energy[ei]).tolist(),sourceRemainder=trace[ei],basePrice=boundary[ri],
       gridEnergy=Ebound.min(axis=(1,2)).tolist(),gridPort=rowbound.min(axis=(1,2)).tolist(),
       originalMeanTrace=float(cut[0]),allModes=mmax)
    dest.with_suffix('.json').write_text(json.dumps(receipt,sort_keys=True)+'\n')
    print('CORRECTED_ALL_MODE_REMOTE_ROW',json.dumps(receipt,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('models','trial','geometry_path','library','bubble','prior','out'):
        p.add_argument(n,type=Path)
    prices(**vars(p.parse_args()))
