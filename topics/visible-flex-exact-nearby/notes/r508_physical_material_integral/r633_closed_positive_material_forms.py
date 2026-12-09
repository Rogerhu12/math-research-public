"""Original positive bilinear forms and all seven material moments of the closed waves."""
import argparse
import ctypes
import hashlib
import json
import math
from decimal import Decimal, localcontext, ROUND_FLOOR
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import bernstein
from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import (
    WEIGHTS, bank_slice, gauss, ld, moments, native_coeff, only, packed_phi,
)
from r623_remote_equilibrated_residuals import TAIL
from r623_remote_positive_ports import CUT_ERROR, PADS, real_geometry
from r623_remote_positive_trials import CAP, CUT, FACE
from r633_coalesced_negative_waves import POSITIVE, SIGMA
from r633_quintic_positive_extensions import OLD, controls, p4_end
from r633_conforming_negative_waves import LD, ROUND, TINY

UP=LD('1.0000003')
FREQ=3*np.arange(355,dtype=LD)
NORM=np.r_[1.,np.full(354,.5)].astype(LD)
RAYS=np.array([[1,0],[0,1],[33/64,1],[1,-5/8]],dtype=LD)


def trace_lower(h):
    """Downward square-integral bounds on each actual turning line above 355."""
    answer=[]
    with localcontext() as dc:
        dc.prec=60
        dc.rounding=ROUND_FLOOR
        for sigma in SIGMA:
            z=Decimal(str(sigma))
            total=Decimal(0)
            best=Decimal(0)
            index=None
            for j in np.flatnonzero(h[356:])+356:
                n=Decimal(3*int(j))
                t=2*n*z
                co=(dc.exp(t).next_minus()+dc.exp(-t).next_minus())/2
                val=abs(Decimal.from_float(float(h[j])))
                term=(val*val)*(n**4)*co
                total+=term
                if term>best:
                    index=int(j)
                    best=term
            answer.append(dict(strip=str(z),theta2=str(total.sqrt().next_minus()),
                               largestMode=index,oneMode=str(best.sqrt().next_minus())))
    return answer


def data(base,side):
    with np.load(only(base/'closed',side+'-quintic-wing-node-jets.npz',POSITIVE[side])) as f:
        t=f['nodes']
        j=f['modes']
        h=f['physicalJets']
    with np.load(only(base/'old',side+'-two-complete-high-trials.npz',OLD[side])) as f:
        if not np.array_equal(f['nodes'],t) or not np.array_equal(f['modes'],j):
            raise ValueError('different original P4 material basis')
        y=f['coefficients']
    face=0 if side=='north' else -1
    cut=-1 if side=='north' else 0
    local=int(side=='north')
    if side=='south':
        y=y[:,:,:,::-1].copy()
    amp=h[face,0,355,local]
    y[:,:,:,local]*=amp
    if not np.array_equal(y[face,0 if face==0 else 1],h[face,0]):
        raise ValueError('different original positive prescribed heights')
    if np.any(h[cut]) or np.any(h[face,1:]) or not np.array_equal(j,np.arange(len(j))):
        raise ValueError('wrong physical boundary data')
    return t,j,h,y,trace_lower(h[face,0,:,1-local])


class AngularFields:
    def __init__(self,jets,old,h,n,fft):
        zero=np.zeros_like(jets[0],dtype=LD)
        yh,ep=controls(jets[0].astype(LD),jets[1].astype(LD),zero,zero,h)
        ol,el=p4_end(old,h,False)
        rr,er=p4_end(old,h,True)
        yo,eo=controls(ol,rr,el,er,h)
        delt=yh-yo
        de=ep+eo+ROUND*(abs(yh)+abs(yo))+TINY
        coef=np.concatenate((yh,delt),axis=2)
        ce=np.concatenate((ep,de),axis=2)
        der=np.diff(coef,axis=0)*5/h
        dr=(ce[1:]+ce[:-1]+ROUND*(abs(coef[1:])+abs(coef[:-1])))*5/h+TINY
        scale=np.full((len(n),1),math.sqrt(2.))
        scale[0]=1
        def grid(values,odd):
            return fft.grid(np.moveaxis(values*scale,1,-1),int(odd))
        self.h=grid(coef,False)
        self.t=grid(der,False)
        self.a=grid(-n*coef,True)
        maxc=np.max(abs(coef)+ce,axis=0)
        maxt=np.max(abs(der)+dr,axis=0)
        bh=np.array([maxt,n*maxc,maxc])
        eh=np.array([np.max(dr,axis=0),n*np.max(ce,axis=0),np.max(ce,axis=0)])
        self.l2=np.sqrt(np.sum(bh**2,axis=1))*UP+TINY
        self.sup=LD('1.415')*np.sum(bh,axis=1)*UP+TINY
        self.error=LD('1.415')*np.sum(eh,axis=1)*UP+TINY

    def evaluate(self,x):
        v=bernstein(5,x)
        t=bernstein(4,x)
        return (np.einsum('qt,tkn->qkn',t,self.t,optimize=True),
                np.einsum('qt,tkn->qkn',v,self.a,optimize=True),
                np.einsum('qt,tkn->qkn',v,self.h,optimize=True))


def slot_product(delta,jets):
    t,a,h=jets
    d,s,g,v=delta
    return np.stack((d*t+s*a,s*t+g*a,v*h))


def measure(side,base,lib,out):
    if np.finfo(LD).nmant<63:
        raise ArithmeticError('extended arithmetic required')
    t,j,jets,old,tail=data(base,side)
    with np.load(only(base/'mesh','installed-weights.npz',WEIGHTS)) as f:
        nodes=f['nodes']
    if len(nodes)!=4120:
        raise ValueError('wrong original material subdivision')
    bank=CollarBank(base/'model',t[0],t[-1])
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('wrong complete cubic coefficient source')
    change=real_geometry(base/'geometry',side)
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),1<<(2*(len(j)+709)).bit_length())
    freq=3*j[:,None].astype(LD)
    x,w,_=gauss()
    count=len(nodes)-1
    out.mkdir(parents=True,exist_ok=True)
    center=np.zeros((count,7,2,355),dtype=float)
    roundoff=np.zeros((count,7,2),dtype=LD)
    squares=np.zeros((count,3,2),dtype=LD)
    zparts=np.zeros((count,2,2),dtype=LD)
    pair=np.zeros((4,4),dtype=LD)
    perr=np.zeros_like(pair)
    pgeom=np.zeros_like(pair)
    slots=np.zeros((count,3,2),dtype=LD)
    visited=np.zeros(count,dtype=int)
    view=None
    qmesh=list(map(Q,nodes))
    qt=list(map(Q,t))
    totals=np.zeros((count,7,2,355),dtype=LD)
    current=-1
    for index,(a,b) in enumerate(zip(qt,qt[1:])):
        field=AngularFields(jets[index:index+2],old[index],ld(b-a),freq,fft)
        for row,left,right in bank_slice(bank,a,b):
            header=bank.rows[row][0]
            if current!=row:
                current=row
                view,mag=native_coeff(fft,bank,row)
            bank_l,bank_r=map(Q,header[:2])
            cuts=[left,*[v for v in qmesh[max(0,int(np.searchsorted(nodes,float(left)))-1):
                                         int(np.searchsorted(nodes,float(right),'right'))+1] if left<v<right],right]
            for l,r in zip(cuts,cuts[1:]):
                im=int(np.searchsorted(nodes,float((l+r)/2),'right')-1)
                while im>0 and qmesh[im]>l:im-=1
                while im<count-1 and qmesh[im+1]<=l:im+=1
                el,er=qmesh[im:im+2]
                if not el<=l<r<=er:raise ValueError('material overlap')
                h=ld(er-el)
                dx=ld(r-l)
                xi=ld((l-a)/(b-a))+ld((r-l)/(b-a))*x
                xb=ld((2*l-bank_l-bank_r)/(bank_r-bank_l))+ld(2*(r-l)/(bank_r-bank_l))*x
                powers=np.stack((np.ones_like(xb),xb,xb*xb,xb**3),axis=1).astype(float)
                D,S,G,V=np.einsum('cpn,qp->cqn',view,powers,optimize=True)
                T,A,H=field.evaluate(np.asarray(xi,dtype=float))
                stress=np.stack((-(D[:,None]*T+S[:,None]*A),
                                 -(S[:,None]*T+G[:,None]*A),-V[:,None]*H))
                fields=np.stack((T,A,H))
                # Every full angular mean is exact on this grid before arithmetic.
                dot=np.einsum('sqin,sqjn->qij',stress,fields,optimize=True)/fft.n
                pair+=dx*np.einsum('q,qij->ij',w,dot.astype(LD))
                # A conservative uniform Fourier arithmetic allowance in each slot.
                amp=slot_product(mag,field.sup)
                ferr=field.error+LD('2e-9')*field.sup+TINY
                serr=slot_product(mag,ferr)+LD('2e-9')*amp+TINY
                perr+=dx*(serr.T@(field.sup+ferr)+amp.T@ferr+LD('2e-9')*(amp.T@field.sup))*UP
                near=max(abs(float(l)-FACE[side]),abs(float(r)-FACE[side]))<.06249-1e-12
                tiny=np.array([4.77e-9,2.54e-9,1.26e-7,.00749] if side=='south'
                              else [4.99e-10,8.06e-10,4.82e-8,.001026])
                delc=(11*np.asarray(header[2:6])+2*TAIL+(np.minimum(change,tiny) if near else change))*UP
                coeff=slot_product(delc,field.l2)
                pgeom+=dx*(coeff.T@field.l2)*UP
                m=tuple(moments(fft,stress[k,:,:2],k==1) for k in range(3))
                phi,dp,_=packed_phi(el,er,l,r,x)
                value=m[2]-FREQ*m[1]
                wr=w*dx
                r0=np.einsum('qs,q,qij->sij',dp,wr,m[0])
                r1=np.einsum('qs,q,qij->sij',phi,wr,value)
                totals[im]+=r0+r1
                dmax=np.array([1,1,2,2,2,2,2],dtype=LD)/h
                basis=LD('3e-10')*amp[:,:2]+serr[:,:2]
                roundoff[im]+=dx*(dmax[:,None]*basis[0]+1062*basis[1]+basis[2])*UP
                squares[im]+=dx*coeff[:,:2]**2*UP
                slots[im]+=dx*field.l2[:,:2]**2*UP
                # For zero-node, zero-P5-derivative tests the full derivative dual
                # also has this first safe bound. A signed P5 primitive is separate.
                gnorm=np.sqrt(np.sum(m[0]**2/NORM,axis=-1))
                qnorm=np.sqrt(np.sum(value**2/NORM,axis=-1))
                common=np.sqrt(LD(709))
                zparts[im,0]+=dx*(np.sqrt(w@(gnorm**2))+common*basis[0])**2*UP
                zparts[im,1]+=dx*(np.sqrt(w@(qnorm**2))+common*(basis[2]+1062*basis[1]))**2*UP
                visited[im]+=1
    # On the true moving pad the new height is radially constant. Its old-P4
    # difference is identically zero. Keep every unknown pad length and both traces.
    face=0 if side=='north' else -1
    cut=-1 if side=='north' else 0
    root=jets[face,0].astype(LD)
    nr=np.linalg.norm(root,axis=0)
    na=np.linalg.norm(freq*root,axis=0)
    pad=PADS[side]+LD('2e-14')
    im=int(np.searchsorted(nodes,FACE[side])-1)
    padslot=np.stack((LD('.4511')*na,LD('2.082')*na,130*nr))
    squares[im]+=pad*padslot**2*UP
    pgeom[:2,:2]+=pad*(LD('2.082')*np.outer(na,na)+130*np.outer(nr,nr))*UP
    slots[im,1]+=pad*na**2*UP
    slots[im,2]+=pad*nr**2*UP
    # Difference fields have boundary -oldCut; no direct or mixed polar term
    # contains the new zero height. Include the complete original true disk.
    oldcut=old[cut,0 if cut==0 else 1].astype(LD)
    cn=np.sqrt(np.sum(oldcut**2*np.sqrt(1+freq**2),axis=0))*UP
    pgeom[2:,2:]+=(CAP[side]+CUT_ERROR[side])*np.outer(cn,cn)*UP
    tailZ=(np.sqrt(zparts[:,0])+np.diff(nodes.astype(LD))[:,None]*np.sqrt(zparts[:,1]))**2*UP
    center[:]=totals
    roundoff+=LD('3e-15')*np.max(abs(totals),axis=-1)+TINY
    ids=np.flatnonzero((visited!=0)|(np.arange(count)==im))
    npz=out/(side+'-closed-positive-seven-and-forms.npz')
    np.savez_compressed(npz,cells=ids,nodes=nodes,body=np.moveaxis(center[ids],2,3),
                        momentRadius=np.asarray(roundoff[ids]*UP,dtype=float),
                        coefficientL2Squared=np.asarray(squares[ids]*UP,dtype=float),
                        referenceZeroDerivativeSquared=np.asarray(tailZ[ids]*UP,dtype=float),
                        fieldL2Squared=np.asarray(slots[ids]*UP,dtype=float),panels=visited[ids])
    finalerr=(perr+pgeom+LD('1e-12')*abs(pair))*UP+TINY
    rays=[]
    for wv in RAYS:
        rr=wv@pair[2:,2:]@wv
        re=abs(wv)@finalerr[2:,2:]@abs(wv)
        rays.append(float(np.sqrt(max(LD(0),rr+re))*UP))
    result=dict(side=side,basis=['new F','new R','new F minus normalized P4 F','new R minus normalized P4 R'],
                center=np.asarray(pair,dtype=float).tolist(),radius=np.asarray(finalerr,dtype=float).tolist(),
                arithmetic=np.asarray(perr*UP+TINY,dtype=float).tolist(),
                physical=np.asarray(pgeom*UP+TINY,dtype=float).tolist(),zeroTurnChangeEnergy=rays,
                rootHighAngularLower=tail,nonempty=len(ids),panels=int(visited.sum()),
                memberSHA=hashlib.sha256(npz.read_bytes()).hexdigest())
    doc=out/(side+'-closed-positive-seven-and-forms.json')
    doc.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('CLOSED_POSITIVE_MATERIAL_FORMS',json.dumps(result,sort_keys=True),hashlib.sha256(doc.read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('side',choices=('south','north'))
    for name in ('base','lib','out'):
        ap.add_argument(name,type=Path)
    measure(**vars(ap.parse_args()))
