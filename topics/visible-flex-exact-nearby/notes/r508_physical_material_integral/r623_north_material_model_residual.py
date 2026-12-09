"""Zero-turn energy residuals of the signed cubic model on all 355 northern trials.

The physical coefficient differences on the fixed wing and the true natural
polar map are independent. The tiny physical segment from the fixed face to
the genuine turn is included here. The model pressure is integrated once
from the natural cut, retaining its angular mean and every product mode.
"""
import argparse
import ctypes
import json
import math
from tempfile import TemporaryDirectory
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_corrected_positive_row import cosgrid, quadrature, geometry
from r623_north_material_turn_basis import VALUES, SLOPES, mesh
from r623_north_material_mixed_centers import material_kernels
from r623_remote_equilibrated_residuals import analyse, bound_coeff
from r623_remote_positive_ports import real_geometry,PADS
from r623_remote_positive_trials import CAP,FACE,CUT
from r623_remote_radial_bubbles import loop_rows
from r623_two_material_responses import TURN
from r623_two_physical_turn_trace_prices import complement_trace
from r623_native_reference_material_defects import only,WEIGHTS

UP=1.000001
TINY=1.e-100
ZETA=3.043
RESERVE=.00277
GATE=1.e-6


class Model:
    def __init__(self,bank,lib,n):
        self.bank=bank;self.fft=Synthesis(lib,n);self.row=-1

    def set_row(self,row):
        if self.row==row:return
        self.row=row;self.hdr=self.bank.rows[row][0]
        self.raw=self.bank.coeff(row)[:,:,:709].copy()
        cp=self.raw.copy();cp[:,:,1:]*=2
        hz=3*np.arange(709)
        cp=np.concatenate((cp,cp[1:2]*hz,-cp[2:3]*hz))
        self.mag=UP*np.sum(abs(cp),axis=(1,2))+TINY
        self.cp=cp;self.grid=None

    def grid_at(self,l,r,u):
        if self.grid is None:
            self.grid=self.fft.grid(self.cp,np.array([0,1,0,0,0,1])[:,None])
        a,b=self.hdr[:2]
        v=((l-a)+(l-b)+2*(r-l)*u)/(b-a)
        powers=np.stack((np.ones_like(v),v,v*v,v**3),axis=1)
        return np.einsum("td,cdn->ctn",powers,self.grid,optimize=True)


def basis_grids(fft,y,ms):
    # Every row is a real orthonormal physical coefficient vector.
    n=len(ms);nt=y.shape[-1];modes=3*ms
    full=np.zeros((5,nt,int(ms[-1])+1))
    full[:,:,ms]=y.transpose(0,2,1)
    freq=3*np.arange(full.shape[-1])
    return tuple(cosgrid(fft,full*mult,odd).transpose(0,2,1)
                 for mult,odd in ((1.,False),(-freq,True),(-freq*freq,False)))


def triangle(y,ms,width):
    result=[]
    for poly,physical in ((VALUES,1.),(SLOPES,1./width)):
        v=np.einsum("ad,aij->dij",poly,y)
        # |P_d|<=1 on the physical element.
        vm=1.415*np.sum(abs(v),axis=0)*physical*UP+TINY
        result.append([np.sum(vm*(3*ms[:,None])**k,axis=0)*UP+TINY for k in range(3)])
    return result[0]+result[1]


def left_multiply(a,B):
    return (a @ B.reshape(5,-1)).reshape((len(a),)+B.shape[1:])


def g_values(model,l,r,x,w,integ,grids,cell,previous,north=True):
    dx=r-l;a,b=cell
    # The quadrature nodes increase in cut-to-turn x=-tau. The original
    # low polynomial and its derivative are evaluated in increasing tau.
    u=1-x if north else x
    d=((l-a)+(l-b)+2*dx*u)/(b-a)
    P=leg.legvander(d,4)
    value=P@VALUES.T;slope=(P@SLOPES.T)/(b-a)
    D,S,G,V,Sa,Ga=(s[:,:,None] for s in model.grid_at(l,r,u))
    h,ha,haa=grids
    H=left_multiply(value,h);Ht=left_multiply(slope,h)
    A=left_multiply(value,ha);HtA=left_multiply(slope,ha);AA=left_multiply(value,haa)
    radial=(D*Ht+S*A)*(1 if north else -1)
    q=-V*H+Sa*Ht+S*HtA+Ga*A+G*AA
    span=q.shape[1:]
    q=q.reshape(len(x),-1)
    lift=previous[None]+dx*(integ@q).reshape((len(x),)+span)
    return radial-lift,previous+dx*(w@q).reshape(span)


def gram(samples,w):
    n,nt=samples.shape[1:]
    a=(np.sqrt(w/n)[:,None,None]*samples).reshape(-1,nt)
    return a.T@a


def spectral_upper(G,scale,absolute=False):
    # Nonnegative dot-product diagonal bounds absolute accumulation in
    # every entry by Cauchy, including each signed off-diagonal addition.
    K=scale[:,None]*scale[None,:]
    diag=np.maximum(0,np.diag(G))+1.e-200
    error=(1.e-8*np.sqrt(diag[:,None]*diag[None,:])+1.e-195)*K
    B=K*G
    floor=max(np.sum(error,axis=1))*UP+TINY
    top=max(np.sum(abs(B),axis=1))*UP+TINY
    if not absolute and top>1.e-140:
        # The numerical eigenvectors merely choose coordinates. The
        # congruence rows and their measured Euclidean Gram certify the bound.
        _,Q=np.linalg.eigh(.5*(B+B.T))
        V=Q.T@B@Q
        E=Q.T@Q-np.eye(len(scale))
        bottom=1-max(np.sum(abs(E),axis=1))-3.e-12*len(scale)
        if bottom>.99:
            d=np.diag(V)
            rt=max(d+np.sum(abs(V-np.diag(d)),axis=1))
            top=min(top,(rt+3.e-12*len(scale)**2*top)/bottom*UP+TINY)
    return math.sqrt(max(0,top)+floor)*UP+TINY


def measure(base,number,lib,out,side="north"):
    # x increases from the outer cut toward the turning latitude.
    # The archived tau and angular bases remain physical in both wings.
    north=side=="north"
    if not north and side!="south":raise ValueError("unknown physical side")
    if north:
        wing_mesh=mesh
    else:
        from r623_south_material_turn_basis import mesh as wing_mesh
    zeta=ZETA if north else 1.276
    reserve=RESERVE if north else .00275
    face=FACE[side]
    cut_index=(-1,1) if north else (0,0)
    face_index=(0,0) if north else (-1,1)
    inward=-1 if north else 1
    fields=base/"fields"; receipt=json.loads(only(base/"basis",f"{side}-material-turn-trials.json").read_text())
    p=only(fields,f"{side}-material-turn-trials-{number:02d}.npz",receipt["bands"][number]["sha256"])
    with np.load(p,allow_pickle=False) as f:
        nodes,ms,J,y=f["nodes"],f["modes"],f["launches"],f["coefficients"]
    if not np.array_equal(nodes,wing_mesh()) or not np.array_equal(y[face_index],np.eye(len(ms))[:,J-ms[0]]):
        raise ValueError("different turning basis")
    bank=CollarBank(base/"model",nodes[0],nodes[-1])
    if sorted(bank.files.values())!=sorted(BANK_SHA):raise ValueError("incorrect signed model")
    transfer=real_geometry(base/"geometry",side)
    x,w,integ=quadrature()
    K=material_kernels(base,int(north))
    with np.load(only(base/"weights","installed-weights.npz",WEIGHTS),allow_pickle=False) as f:
        old_nodes=f["nodes"].astype(np.longdouble)
    ti=np.searchsorted(old_nodes,TURN[int(north)][0],side="right")-1
    zd,zh=complement_trace(old_nodes,ti,*np.asarray(TURN[int(north)],dtype=np.longdouble))
    K=np.vstack((K,np.asarray(zd,dtype=float)*UP,np.asarray(zh,dtype=float)*UP))
    highest=int(ms[-1])+708;n=1<<(2*(highest+1)-1).bit_length()
    model=Model(bank,ctypes.CDLL(str(lib.resolve())),n)
    fft=model.fft;nc=len(J)
    grams=np.zeros((4,nc,nc));corrected=np.zeros((6,nc,nc));pad=PADS[side]
    adjustment=np.zeros((highest+1,nc));adjust_grid=np.zeros((n,nc));scratch=TemporaryDirectory()
    # The initial auxiliary pressure is exactly the complete model cap on
    # the dyadic outside trace. Synthesis of that polynomial is enclosed.
    c=np.zeros((nc,int(ms[-1])+1)); c[:,ms]=(3*CAP[side]*ms[:,None]*y[cut_index]).T
    prev=cosgrid(fft,c).T
    prev_error=1.e-10*1.415*np.sum(abs(c),axis=1)+TINY
    radmag=np.max(abs(prev),axis=0)*UP+prev_error
    gates=np.r_[face-inward*np.array([GATE,.005997,.06249]),7.11 if north else 4.29]
    near_length=0.;worst=np.zeros(4);steps=skipped=0
    for e in (range(len(nodes)-2,-1,-1) if north else range(len(nodes)-1)):
        a,b=nodes[e:e+2]
        H,A,AA,T,TA,_=triangle(y[e],ms,b-a)
        low=float(max(np.max(A),np.max(T),np.max(AA),np.max(TA),np.max(H)))<1.e-13
        grids=None if low else basis_grids(fft,y[e],ms)
        records=[]
        overlaps=list(loop_rows(bank,a,b,gates))
        if north:overlaps.reverse()
        to_disk=len(overlaps)*len(x)*n*nc*8>150000000
        for l,r,row in overlaps:
            dx=r-l;model.set_row(row);D,S,G,V,Sa,Ga=model.mag
            mp=(D*T+S*A)*UP+TINY
            mq=(V*H+Sa*T+S*TA+Ga*A+G*AA)*UP+TINY
            dmax=(max(abs(l-face),abs(r-face))+pad)*UP
            near=dmax<.06249
            _,dmin,cmax,ell,_,_=bound_coeff(model.raw,model.hdr,l,r,near,side,transfer)
            small=l<face+GATE if north else r>face-GATE
            if not small and ell<=0:
                _,dmin,cmax,ell,_,_=geometry(fft,model.raw,model.hdr,l,r,side,transfer,near)
            if not small and ell<=0:raise ArithmeticError("unresolved true angular lower bound")
            mult=1/dmin+zeta**2/(reserve*dmin)
            hard=0.
            if small:
                if dmax>1.0001e-5:raise ValueError("wrong weak root region")
                hard=(1.2*math.sqrt(dmax/.05)*(2e4+3*highest*cmax))**2
                near_length+=dx
            else:
                mult+=cmax**2/ell
            if low:
                # Keep the old represented primitive. All skipped increments
                # of the exact primitive are paid by their true norm.
                inc=dx*mq
                err=(mp+radmag+prev_error+inc)*UP+TINY
                g=None;gg=np.zeros((nc,nc));skipped+=1
            else:
                g,newprev=g_values(model,l,r,x,w,integ,grids,(a,b),prev,north)
                gg=gram(g,w)
                inc=dx*3.e-10*mq+5.e-14*(radmag+dx*mq)+TINY
                err=(5.e-10*(mp+3*dx*mq)+prev_error+inc+1.e-13*radmag)*UP+TINY
                prev=newprev
                radmag=np.max(abs(prev),axis=0)*UP+TINY
            prev_error=(prev_error+inc)*(1+4.e-15)+TINY
            errGram=err[:,None]*err[None,:]
            grams[0]+=dx*mult*gg;grams[1]+=dx*hard*gg
            grams[2]+=dx*mult*errGram;grams[3]+=dx*hard*errGram
            worst=np.maximum(worst,[np.sqrt(max(np.diag(gg))),max(err),mult,hard])
            saved=g
            if to_disk and g is not None:
                saved=Path(scratch.name)/f"{len(records)}.npy";np.save(saved,g,allow_pickle=False)
            u=((b-r if north else l-a)+dx*x)/(b-a)
            records.append((saved,u,dx,mult,hard,err,small,ell,dmax))
            steps+=1
        # A second admissible pressure resets only off-block harmonics >=8.
        # The reset coefficients below are an explicit binary64 choice.
        # Endpoint values need not approximate a prescribed conormal.
        if low:
            endpoint=np.zeros_like(prev)
        else:
            edge=a if north else b
            D,S,*_=model.grid_at(edge,edge,np.array([0.]))
            h,ha,haa=grids
            left=leg.legvander(np.array([-1. if north else 1.]),4)
            endpoint=-inward*(D[0,:,None]*left_multiply(left@SLOPES/(b-a),h)[0]+
                      S[0,:,None]*left_multiply(left@VALUES.T,ha)[0])
        chosen=analyse(fft,(endpoint-prev).T,highest+1,False).T.copy()
        chosen[:8]=0.;chosen[ms]=0.
        new_grid=cosgrid(fft,chosen.T).T
        eta_error=5.e-10*1.415*np.sum(abs(chosen)+abs(adjustment),axis=0)+TINY
        freq=3*np.arange(highest+1)
        df=(chosen-adjustment)/(b-a)
        angular=df[1:]/freq[1:,None]
        ag=angular.T@angular;ag1=df.T@df
        for saved,u,dx,mult,hard,err,small,ell,dmax in records:
            delta=adjust_grid[None]+u[:,None,None]*(new_grid-adjust_grid)[None]
            if saved is None:newg=-delta
            elif isinstance(saved,Path):
                newg=np.load(saved,allow_pickle=False)-delta;saved.unlink()
            else:newg=saved-delta
            gg=gram(newg,w)
            er=err+eta_error
            absolute=er[:,None]*er[None,:]
            corrected[0]+=dx*mult*gg;corrected[1]+=dx*hard*gg
            corrected[2]+=dx*mult*absolute;corrected[3]+=dx*hard*absolute
            if small:corrected[5]+=dx*(1.2**2)*(dmax/.05)*ag1
            else:corrected[4]+=dx*ag/ell
        adjustment=chosen;adjust_grid=new_grid
    scratch.cleanup()
    corrected[1]*=near_length*UP;corrected[3]*=near_length*UP;corrected[5]*=near_length*UP
    grams[1]*=near_length*UP
    grams[3]*=near_length*UP
    rank=J
    padded=[]
    prices=[];choices=[];both=[]
    for scale in np.sqrt(K[:,J]):
        a0=max(scale);a1=max(3*rank*scale);a2=max((3*rank)**2*scale)
        finalG=(prev.T@prev)/n
        endp=spectral_upper(finalG,scale)+np.linalg.norm(prev_error*scale)*UP+TINY
        pd=endp+.451*a1
        pdt=3*highest*endp+3e5*a1+.451*a2
        deriv=3e5*a1+3*a2+10*pdt+2e4*pd+66*a0+zeta*pd
        root=math.sqrt(pad/.05)*pd+1.2*pad*math.sqrt(pad/.05)*deriv
        padded.append(root*UP+TINY)
        parts=[spectral_upper(g,scale,absolute=(k>=2)) for k,g in enumerate(grams)]
        endcor=prev+adjust_grid
        da=1.415*5.e-10*np.sum(abs(adjustment),axis=0)+TINY
        pc=spectral_upper((endcor.T@endcor)/n,scale)+np.linalg.norm((prev_error+da)*scale)*UP
        pdc=pc+.451*a1
        pdtc=3*highest*pc+3e5*a1+.451*a2
        rc=math.sqrt(pad/.05)*pdc+1.2*pad*math.sqrt(pad/.05)*(3e5*a1+3*a2+10*pdtc+2e4*pdc+66*a0+zeta*pdc)
        alts=[spectral_upper(g,scale,absolute=(k in (2,3))) for k,g in enumerate(corrected)]+[rc*UP+TINY]
        originals=parts+[padded[-1]]
        q0=sum(originals)*UP+TINY;q1=sum(alts)*UP+TINY
        choices.append(int(q1<q0));both.append([q0,q1])
        prices.append((alts if q1<q0 else originals)+[min(q0,q1)])
    out.mkdir(parents=True,exist_ok=True)
    dest=out/f"{side}-model-residual-gram-{number:02d}.npz"
    np.savez_compressed(dest,launches=J, signedCenterGrams=grams[:2], errorGramsOnAbsoluteCoefficients=grams[2:], kernels=K[:,J], prices=[v[-1] for v in prices], both=both,
                        actualPad=padded, endPressureSquare=finalG, endPressureError=prev_error,
                        adjustedCenterGrams=corrected[[0,1,4,5]], adjustedErrorGramsOnAbsoluteCoefficients=corrected[2:4])
    q=dict(block=number,first=int(J[0]),last=int(J[-1]),steps=steps,smallSkipped=skipped,
           grid=n,nearLength=near_length,largest=worst.tolist(),prices=prices,both=both,chosen=choices,sha256=digest(dest),
           fixedWing="whole signed 709 model",pad="true fixed-face to turning time",
           excluded="physical coefficient differences on fixed wing and true outer cap variation")
    (out/f"{side}-model-residual-gram-{number:02d}.json").write_text(json.dumps(q,sort_keys=True))
    print("NORTH_SIGNED_MODEL_GRAM",json.dumps(q,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("base",type=Path);p.add_argument("block",type=int)
    p.add_argument("library",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--side",choices=("north","south"),default="north")
    a=p.parse_args();measure(a.base,a.block,a.library,a.out,a.side)
