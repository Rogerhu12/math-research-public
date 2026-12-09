"""Test the two northern P4 high lifts on the complete R607 positive domain.

Each column has two admissible witnesses for its exact physical turning
height. One is the literal constant extension. The other continues its
computed radial derivative across the uncertain turning pad and restores
continuity with a small explicit tent on the material side of the face.
"""
import argparse
import ctypes
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg

import r623_north_material_coefficient_grams as coarse
import r623_north_weak_gauss_and_polar as actual
from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_corrected_positive_row import cosgrid,geometry,quadrature
from r623_native_reference_material_defects import only
from r623_north_material_model_residual import Model,basis_grids,triangle,g_values,gram
from r623_north_material_turn_basis import mesh,SLOPES
from r623_remote_equilibrated_residuals import bound_coeff
from r623_remote_positive_ports import PADS
from r623_remote_positive_trials import CAP,FACE
from r623_remote_radial_bubbles import loop_rows

INPUT="ba5cfc88cd9d307da96361cb9035f457f4eaebf9ca80e6162a52b4d9a2fccad8"
UP=1.000006
SMALL=1.e-95
ZETA=3.043
MASS=.00277
GATE=1.e-6
CUT_H=46.173337
TENT=.001


def norms(array):
    return np.sqrt(np.sum(array*array,axis=0))*UP+SMALL


def fixed_coefficients(base,nodes,y,ms):
    # The 208 radial moment arrays are independent of the number of
    # columns. Use exactly the two new polynomial inputs in their slots.
    co,er,wm,_=actual.local_forms(base,nodes)
    old,oe,info=coarse.integrate(base,nodes)
    ix=np.arange(2)
    data=[(0,len(ms),ix,y)]
    gc,ge=actual.native_gram(co,er,data)
    cuts=y[-1,1]
    # Only the angular near-face functional is required from the first
    # local geometry calculation. Its radial moments are independent of
    # the number of high columns and include derivatives through order two.
    nd=np.zeros(2);na=np.zeros(2)
    for e in range(len(nodes)-1):
        if not np.any(oe[e,1]):continue
        v=y[e];magn=abs(v)
        for j in range(3):
            freq=(3*ms)**(2*j)
            tv=np.einsum("ad,dmk->amk",old[e,1,j],v)*freq[None,:,None]
            ta=np.einsum("ad,dmk->amk",oe[e,1,j],magn)*freq[None,:,None]
            nd+=np.einsum("amk,amk->k",v,tv)
            na+=np.einsum("amk,amk->k",magn,ta)
    weak=actual.weak_bounds(nodes,data,wm)
    center=np.maximum(0.,np.diag(np.sum(gc,axis=0))[:2])
    error=np.diag(np.sum(ge,axis=0))[:2]
    body=np.sqrt(center+error)*UP+SMALL
    near=np.sqrt(np.maximum(0,nd)+coarse.QUAD_PAD*na+SMALL)*UP+SMALL
    w=np.max(weak[:,:2],axis=0)*UP+SMALL
    modes=3*ms[1:]
    ch=norms(cuts[1:]*(1+modes[:,None]**2)**.25)
    ca=(4.099099e-6+1.235e-9+8.88e-8)*CUT_H+(1.235e-9+8.88e-8)*math.sqrt(8.108405)
    cq=(1.235e-9+8.88e-8)*CUT_H+.00012*math.sqrt(8.108405)
    cap=(ca*abs(cuts[0])+cq*ch)*UP+SMALL
    return np.array([body,near,w,cap])


def pad_test(bank,model,face,row,prev,er,y0,width,ms,n):
    # Signed endpoint slope chosen as an actual binary64 polynomial.
    # An exact opposite shift of the interior witness is unnecessary:
    # this number defines the affine correction and is recorded verbatim.
    hz=3*ms
    endpoint=np.array([1.,-1.,1.,-1.,1.])@SLOPES.T
    slope=np.einsum("a,amj->mj",endpoint,y0)/width
    root=y0[0]
    D,S,*_=model.grid_at(face,face,np.array([0.]))
    ds=cosgrid(model.fft,slope.T).T
    ag=cosgrid(model.fft,(-hz[:,None]*root).T,True).T
    dt=norms(slope)
    dta=norms(slope*hz[:,None])
    dtaa=norms(slope*hz[:,None]**2)
    h=norms(root);a=norms(root*hz[:,None]);aa=norms(root*hz[:,None]**2)
    g= D[0,:,None]*ds+S[0,:,None]*ag-prev
    pad=PADS["north"]
    l,r=model.hdr[:2]
    if not l<=face-pad<=face<=r:
        raise ValueError("the single signed coefficient slab does not cover the true turning pad")
    # Changes of the physical scalar field and of each native cubic
    # from the interior face to the genuine turn are kept separately.
    phase=2*pad/(r-l)*UP
    deriv=2*np.sum(abs(model.raw)*np.arange(4)[None,:,None],axis=(1,2))*UP
    from r623_remote_equilibrated_residuals import TAIL
    ds_error=(11*np.asarray(model.hdr[2:4])+2*TAIL[:2]+np.array([4.99e-10,8.06e-10])+phase*deriv[:2])*UP
    # 4096/8192 synthesis of the finite candidate plus coefficient values
    # uses the same fixed butterfly; this common pointwise guard is free
    # of independent-output rounding assumptions.
    rt=1.415*5e-10*(model.mag[0]*np.sum(abs(slope),axis=0)+
                     model.mag[1]*np.sum(abs(hz[:,None]*root),axis=0))*UP+SMALL
    pp=norms(prev)/math.sqrt(n)+er
    pd0=(pp+.451*a)*UP
    pdt0=(3*(ms[-1]+708)*pp+3e5*a+.451*aa)*UP
    direct0=3e5*a+3*aa+10*pdt0+2e4*pd0+66*h+ZETA*pd0
    original=math.sqrt(pad/.05)*pd0+1.2*pad*math.sqrt(pad/.05)*direct0
    pd=norms(g)/math.sqrt(n)+er+rt+ds_error[0]*dt+ds_error[1]*a+.451*pad*dta
    va=a+pad*dta;vaa=aa+pad*dtaa
    gp=3e5*(dt+va)+3.212*dta+.451*vaa+3*(ms[-1]+708)*pp
    av=3e5*(dt+va)+.451*dta+3*vaa
    direct=av+10*gp+2e4*pd+66*(h+pad*dt)+ZETA*pd
    affpad=(math.sqrt(pad/.05)*pd+1.2*pad*math.sqrt(pad/.05)*direct)*UP+SMALL
    # Cut-to-turn signs only affect centers. The tiny ramp is charged
    # by a separate dual estimate, including an angular IBP at the true root.
    T=pad*dt/TENT; A=pad*dta;H=pad*dt
    TA=pad*dta/TENT; AA=pad*dtaa
    rr=3.212*T+.451*A;ar=.451*T+3*A
    z=66*H+ZETA*rr
    far2=TENT*(rr*rr/.05+z*z/(MASS*.05))
    # Integral from GATE to TENT of 1/ell; R623 near bound is
    # ell >= .63*(tau-face)/(36.1*UP) on this entire compact subinterval.
    far2+=36.1/.63*math.log(TENT/GATE)*UP*(ar+10*rr)**2
    rrtheta=3e5*(T+A)+3.212*TA+.451*AA
    artheta=3e5*(T+A)+.451*TA+3*AA
    weak=1.2*GATE*math.sqrt((GATE+pad)/.05)*(artheta+2e4*rr+10*rrtheta)
    tent=(np.sqrt(far2)+weak)*UP+SMALL
    # For subsequent evaluation against a prescribed P4 material trial:
    # maximum radial, angular and value moments of the same added trial.
    # On the pad its radial slot has size dt, while the low test derivative
    # is zero; on the fixed wing the radial slot has size pad*dt/TENT.
    radius=dict(d=dt.tolist(),dtheta=dta.tolist(),dthetatheta=dtaa.tolist(),
                fixedTent=[(TENT*rr*UP).tolist(),(TENT*ar*UP).tolist(),(TENT*66*H*UP).tolist()],
                padExtra=[(pad*(.451*dt+3*pad*dta)*UP).tolist(),(pad*pad*66*dt*UP).tolist()])
    return original*UP+SMALL,affpad,tent,radius,slope


def run(base,lib,out):
    p=only(base/"high","north-two-complete-high-trials.npz",INPUT)
    with np.load(p,allow_pickle=False) as f:
        nodes=f["nodes"];ms=f["modes"];Y=f["coefficients"]
        if not np.array_equal(Y[0,0],f["root"]) or not np.array_equal(Y[:-1,1],Y[1:,0]):
            raise ValueError("nonconforming high trial")
    if not np.array_equal(nodes,mesh()) or not np.array_equal(ms,np.arange(2097)):
        raise ValueError("different complete northern modal field")
    # Compute numerator energies for remote and bare incident separately.
    # The incident's exact final divisor is sqrt(1134226).
    stat=fixed_coefficients(base,nodes,Y,ms)
    bank=CollarBank(base/"bank",nodes[0],nodes[-1])
    if sorted(bank.files.values())!=sorted(BANK_SHA):raise ValueError("wrong complete original library")
    transfer=coarse.geometry(base)
    highest=int(ms[-1])+708;n=1<<(2*(highest+1)-1).bit_length()
    model=Model(bank,ctypes.CDLL(str(lib.resolve())),n)
    x,w,integ=quadrature()
    prev=cosgrid(model.fft,(3*CAP["north"]*ms[:,None]*Y[-1,1]).T).T
    er=(1.e-10*1.415*np.sum(abs(3*CAP["north"]*ms[:,None]*Y[-1,1]),axis=0)+SMALL)*UP
    mag=np.max(abs(prev),axis=0)*UP+er
    grams=np.zeros((4,2))
    near_length=0.;points=0
    gates=[nodes[0]+GATE,nodes[0]+.005997,nodes[0]+.06249,7.11]
    for e in range(len(nodes)-2,-1,-1):
        l0,r0=nodes[e:e+2];h=r0-l0
        H,A,AA,T,TA,_=triangle(Y[e],ms,h)
        skip=bool(np.max(np.r_[H,A,AA,T,TA])<1.e-13)
        grids=None if skip else basis_grids(model.fft,Y[e],ms)
        for l,r,row in reversed(list(loop_rows(bank,l0,r0,gates))):
            model.set_row(row);D,S,G,V,Sa,Ga=model.mag
            dx=r-l
            mp=(D*T+S*A)*UP+SMALL
            mq=(V*H+Sa*T+S*TA+Ga*A+G*AA)*UP+SMALL
            dm=r-nodes[0]+PADS["north"]
            near=dm<.06249
            _,d,c,ell,_,_=bound_coeff(model.raw,model.hdr,l,r,near,"north",transfer)
            small=l<nodes[0]+GATE
            if not small and ell<=0:
                _,d,c,ell,_,_=geometry(model.fft,model.raw,model.hdr,l,r,"north",transfer,near)
            if not small and ell<=0:raise ValueError("missing positive angular bound")
            mult=1/d+ZETA**2/(MASS*d);hard=0.
            if small:
                hard=(1.2*math.sqrt(dm/.05)*(2e4+3*highest*c))**2
                near_length+=dx
            else:mult+=c*c/ell
            if skip:
                inc=dx*mq;E=(mp+mag+er+inc)*UP+SMALL;gg=np.zeros(2)
            else:
                g,q=g_values(model,l,r,x,w,integ,grids,(l0,r0),prev)
                gg=np.diag(gram(g,w))
                inc=dx*3.e-10*mq+5.e-14*(mag+dx*mq)+SMALL
                E=(5.e-10*(mp+3*dx*mq)+er+inc+1.e-13*mag)*UP+SMALL
                prev=q;mag=np.max(abs(prev),axis=0)*UP+SMALL
            er=(er+inc)*(1+4.e-15)+SMALL
            grams+=dx*np.array([mult*gg,hard*gg,mult*E**2,hard*E**2])
            points+=1
    model.set_row(0)
    constant,affine,tent,data,slope=pad_test(bank,model,nodes[0],0,prev,er,Y[0],nodes[1]-nodes[0],ms,n)
    grams[[1,3]]*=near_length*UP
    nominal=np.sqrt(grams*UP+SMALL).sum(axis=0)*UP+SMALL
    den=np.array([1.,math.sqrt(1134226)])
    fixed=(nominal+stat.sum(axis=0))*UP+SMALL
    options=np.stack((fixed+constant,fixed+affine+tent))/den*UP+SMALL
    out.mkdir(parents=True,exist_ok=True)
    dest=out/"north-high-physical-energy.npz"
    np.savez_compressed(dest,nominal=nominal,fixedPhysical=stat,constantPad=constant,affinePad=affine,
                        fixedTent=tent,rootSlope=slope,allEnergy=options,modelGramDiagonal=grams,
                        rootSlopeCharges=json.dumps(data),trialSHA=INPUT)
    detail=dict(sha256=digest(dest),options=options.tolist(),constantPad=(constant/den).tolist(),
                affinePad=(affine/den).tolist(),tent=(tent/den).tolist(),nominal=(nominal/den).tolist(),
                fixedPhysical=(stat/den).tolist(),slopeMoments=data,panels=points,samples=n,
                numericalConventions="remote in physical units, incident divided by sqrt(1134226)")
    (out/"north-high-physical-energy.json").write_text(json.dumps(detail,sort_keys=True))
    print("NORTH_TWO_HIGH_ENERGIES",json.dumps(detail,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("base",type=Path);p.add_argument("lib",type=Path)
    p.add_argument("out",type=Path);run(**vars(p.parse_args()))
