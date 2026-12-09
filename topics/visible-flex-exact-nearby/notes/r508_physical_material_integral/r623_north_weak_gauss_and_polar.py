"""Use the actual weak Gauss density, local C2 geometry and the polarized cut graph."""
import argparse
import json
import math
from pathlib import Path
import numpy as np

import r623_north_material_coefficient_grams as old
from r623_physical_correction_and_passive_differences import ALLOW,CAND,scalar_jets
from r623_positive_native_material_source_prices import positive_rates

UP=old.UP
SMALL=1e-100
FIRST_SHA='afda0b12f340150177d0a55b10171431704c1eafbd1d4aec764e2e70deb498b6'
# The multiplier for N=w^2 FJ is zero for distance <=.02 and one above .04.
T0=.02
T1=.04


def physical_data(base):
    with np.load(old.only(base/'candidate','candidate-slot-comparison.npz',CAND)) as v:
        nodes=v['nodes']
        ratios=v['ratio'].astype(old.LD)
        smooth=ratios.copy()
        smooth[:,3]=v['smoothHssRatio']
        area=(v['integratedCapHss'].astype(old.LD)+v['integratedCollarHss'].astype(old.LD))*UP+SMALL
    rows=np.array(json.loads(old.only(base/'candidate','jet-allowance.json',ALLOW).read_text()),
                  dtype=old.LD)
    native=json.loads((Path(__file__).resolve().parents[1]/
             '2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    assert rows.shape==(582,10) and native['keys'][7:9]==['wmax','invWmax']
    return nodes,ratios,smooth,area,rows,np.array(native['groups'],dtype=old.LD),np.array(native['upper'],dtype=old.LD)


def local_forms(base,mesh):
    native,ratios,smooth,area,rows,groups,coeff=physical_data(base)
    bank=old.CollarBank(base/'bank',mesh[0],mesh[-1])
    assert sorted(bank.files.values())==sorted(old.BANK_SHA)
    transfer=old.geometry(base)
    extra=sorted(set([mesh[0]+v for v in [old.GATE,T0,T1,.005997,.06249]]
                     +[6.757,6.86,7.11]+[float(x) for x in groups if mesh[0]<x<mesh[-1]]))
    moments=np.zeros((208,3,3,5,5))
    guards=np.zeros_like(moments)
    hmult=np.zeros((208,3))
    rates=np.zeros(4);count=0;cut_int=0.;jold=-1
    for e,(lo,hi) in enumerate(zip(mesh,mesh[1:])):
        left=lo
        points=[p for p in extra if lo<p<hi]+[hi]
        while left<hi:
            i=np.searchsorted(native,left,side='right')-1
            j=np.searchsorted(bank.starts,left,side='right')-1
            hdr=bank.rows[j][0]
            right=min(hdr[1],native[i+1],*(a for a in points if a>left))
            assert native[i]<=left<right<=native[i+1] and hdr[0]<=left<right<=hdr[1]
            raw=bank.coeff(j)[:,:,:709]
            near=right<=mesh[0]+.06249
            delta,d,c,ell,_,berr=old.bound_coeff(raw,hdr,left,right,near,old.SIDE,transfer)
            if i!=jold:
                jet=scalar_jets(native,i,rows,ratios)
                sm=scalar_jets(native,i,rows,smooth)[3]
                jold=i
            h=right-left
            # positive_rates normally prices degree-six fields on the full
            # material cell. Here each P4 combination lives on the overlap.
            # Its L-infinity/L2 price is 5/sqrt(h). This area substitution
            # realizes precisely that rate, with no allocation of the same
            # area across overlaps assumed.
            eq=old.LD(25)/49*old.LD(native[i+1]-native[i])/old.LD(h)*area[i]*UP
            physical,_=positive_rates(native,old.LD(left),old.LD(right),i,1,
                                      jet,sm,eq,groups,coeff)
            # The explicit northern conformal homothety and rounding of its
            # physical scalar K are retained in the radially regular remainder.
            physical=np.array(physical,dtype=float)
            physical[3:]+=2e-9
            change=np.minimum(delta[:3],berr[:3]+physical[:3]*UP)
            dd,ss,gg=change
            qmin=max(0.,min(1.,(left-(mesh[0]+T0))/(T1-T0))-1e-12)
            regular_v=berr[3]+physical[4]*UP
            residual_v=min(max(delta[3],regular_v)*UP,berr[3]+
                    (physical[4]+(1-qmin)*max(0.,physical[3]-physical[4]))*UP)
            # Min/interpolation is applied only to the complementary part.
            # The complete q*N test below is added independently.
            rates=np.maximum(rates,[dd,ss,gg,residual_v])
            fee=np.zeros((3,3,2))
            fee[0,0,1]=2*dd**2/d
            fee[0,1,0]=2*ss**2/d
            fee[2,0,1]=3*old.ZETA**2*dd**2/(old.MASS*d)
            fee[2,1,0]=3*old.ZETA**2*ss**2/(old.MASS*d)
            fee[2,0,0]=3*residual_v**2/(old.MASS*d)
            if left>=mesh[0]+old.GATE:
                assert ell>0
                fee[1,0,1]=2*(ss+c*dd)**2/ell
                fee[1,1,0]=2*(gg+c*ss)**2/ell
                fi=min(1/.2326,math.exp(old.ZETA*(mesh[-1]-left+1e-14)))
                cut_int+=h*fi**2*(1/d+c*c/ell)*UP
            else:
                assert right<=mesh[0]+old.GATE
            if right>mesh[0]+T0:
                assert left>=mesh[0]+T0 and ell>0
                z=1/math.sqrt(old.MASS*d)
                za=1/math.sqrt(ell)
                zt=1/math.sqrt(d)+c*za+old.ZETA*z
                # W_theta=-2(pM+aC), W_tau=-2(pX+aM). The positive-wing
                # bounds w<1.726, |p|/w<1.541, |a|/w<.721, |X|<8.218,
                # |C|<12.253 and |M|<1.477 give each absolute derivative <60.
                wmin=1.1245
                step=1/(T1-T0)+1e-9 if left<mesh[0]+T1 else 0.
                factors=3/wmin*np.array([(1+step+120/wmin)*z+za+zt,z,z])
                hmult[e]=np.maximum(hmult[e],factors*UP)
            span=hi-lo
            old.add_moments(moments[e],guards[e],h,((left-lo)+(right-hi))/span,h/span,span,fee*UP)
            count+=1;left=right
    first=1.2*math.sqrt((old.GATE+old.PAD+1e-14)/.05)/.2326
    cut_norm=(first+math.sqrt(cut_int))*UP
    return moments,guards,hmult,dict(native=len(bank.rows),newOverlaps=count,
                           cutIntegral=cut_int,cutNorm=cut_norm,maxEffective=rates.tolist())


def weak_bounds(mesh,fields,hmult):
    # Row e bounds the transformed H1 test on that element, with the local
    # true zero-turn energy. Global disjoint energies sum, so take max_e.
    result=np.zeros((len(mesh)-1,355))
    sh=np.array([1,1,2/3,2/5,2/7])
    for lo,hi,ix,co in fields:
        n=3*np.arange(lo,hi)
        amp=np.full(len(n),math.sqrt(2)*UP)
        if lo==0: amp[0]=1
        a=np.einsum('a,m,eamj->ej',sh,amp,abs(co))
        at=np.einsum('m,emj->ej',amp,abs(co[:,1]-co[:,0])+
                     1e-14*(abs(co[:,0])+abs(co[:,1]))+2*np.sum(abs(co[:,2:]),axis=1))
        at/=np.diff(mesh)[:,None]
        ang=np.einsum('a,m,eamj->ej',sh,amp*n,abs(co))
        result[:,ix]=1.220e-15*UP*(hmult[:,0,None]*a+
                          hmult[:,1,None]*at+hmult[:,2,None]*ang)
    return result


def native_gram(cm,em,fields):
    # Simultaneously evaluate the retained signed overlaps for the three
    # separate ordinary test-energy slots at the freshly measured weights.
    g=np.zeros((3,355,355)); a0=np.zeros_like(g)
    for e in range(len(cm)):
        for b,(lo,hi,ix,C) in enumerate(fields):
            freq=3*np.arange(lo,hi,dtype=float)
            v=C[e];vi=abs(v)
            y=np.zeros((3,*v.shape)); ya=np.zeros_like(y)
            for p in range(2):
                scales=freq**(2*p)
                y+=np.einsum('fad,dmj->famj',cm[e,:,p],v)*scales[None,None,:,None]
                ya+=np.einsum('fad,dmj->famj',em[e,:,p],vi)*scales[None,None,:,None]
            for lo2,hi2,ix2,C2 in fields[:b+1]:
                l,r=max(lo,lo2),min(hi,hi2)
                if not l<r:continue
                v2=C2[e,:,l-lo2:r-lo2].reshape(-1,len(ix2))
                yp=y[:,:,l-lo:r-lo].reshape(3,-1,len(ix))
                ap=ya[:,:,l-lo:r-lo].reshape(3,-1,len(ix))
                ab=v2.T@yp;ma=abs(v2).T@ap
                g[:,ix2[:,None],ix[None,:]]+=ab
                a0[:,ix2[:,None],ix[None,:]]+=ma
                if ix[0]!=ix2[0]:
                    g[:,ix[:,None],ix2[None,:]]+=ab.transpose(0,2,1)
                    a0[:,ix[:,None],ix2[None,:]]+=ma.transpose(0,2,1)
    return (g+g.transpose(0,2,1))*.5,(np.maximum(a0,a0.transpose(0,2,1))*old.QUAD_PAD+SMALL)


def run(base,out):
    mesh,fields,cuts,hashes=old.load_fields(base)
    prior=old.only(base/'previous','north-material-coefficient-and-cap-grams.npz',FIRST_SHA)
    with np.load(prior) as f:
        near=f['centers'][1];nearerr=f['radii'][1]
        cases=dict(zip(f['labels'].tolist(),f['kernels']))
    cm,em,hm,info=local_forms(base,mesh)
    weak=weak_bounds(mesh,fields,hm)
    grams,radii=native_gram(cm,em,fields)
    cutnorm=min(info['cutNorm'],math.sqrt(42145.742))
    osc=math.sqrt(8.108405)
    m=4.099099e-6; terr=1.235e-9; change=8.88e-8
    # Use the whole .00012 for Q--Q; only the pinned constant-column
    # measurement and the full transfer are needed to improve the mean terms.
    meanCharge=(m+terr+change)*cutnorm+(terr+change)*osc
    oscCharge=(terr+change)*cutnorm+.00012*osc
    q=np.sqrt(1+9*np.arange(1,len(cuts),dtype=float)**2)
    oscCut=cuts[1:].T@(q[:,None]*cuts[1:])
    oscRad=2e-10*(abs(cuts[1:]).T@(q[:,None]*abs(cuts[1:])))+SMALL
    rows={}
    for label,k in cases.items():
        sch=[old.eigen_upper(g,r,k) for g,r in zip(grams,radii)]
        bulk=old.eigen_upper(grams.sum(axis=0),radii.sum(axis=0),k)
        n=old.eigen_upper(near,nearerr,k)
        w=float(np.max(np.linalg.norm(weak*np.sqrt(k)[None,:],axis=1))*UP)
        mc=meanCharge*np.linalg.norm(cuts[0]*np.sqrt(k))*UP
        oc=oscCharge*old.eigen_upper(oscCut,oscRad,k)
        rows[label]=dict(radial=sch[0],angular=sch[1],value=sch[2],jointBulk=bulk,
             near=n,gaussWeak=w,polarMean=mc,polarOsc=oc,total=(bulk+n+w+mc+oc)*UP)
    out.mkdir(parents=True,exist_ok=True)
    fp=out/'north-local-physical-and-weak-Gauss-grams.npz'
    np.savez_compressed(fp,slots=grams,radii=radii,rootAngular=near,rootRadius=nearerr,
        weak=weak,cutMean=cuts[0],cutOsc=oscCut,cutOscRadius=oscRad,
        capConstants=[meanCharge,oscCharge],labels=list(cases),kernels=np.stack(list(cases.values())))
    info.update(sha256=old.digest(fp),rows=rows,fields=hashes,cutConstants=[meanCharge,oscCharge])
    (out/'north-local-physical-and-weak-Gauss-grams.json').write_text(
        json.dumps(info,sort_keys=True,allow_nan=False)+'\n')
    print('LOCAL_GEOMETRY_AND_TRUE_POLAR',json.dumps({k:v for k,v in info.items() if k!='fields'},sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    run(**vars(p.parse_args()))
