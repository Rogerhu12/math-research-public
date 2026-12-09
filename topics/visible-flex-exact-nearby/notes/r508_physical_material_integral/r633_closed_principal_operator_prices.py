"""Reprice the four complete meridian residuals with local principal coefficients and a joint weak Gauss test."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

from material_terminal_all_radial_recovery import held_jets
from r623_native_reference_material_defects import MASS,WEIGHTS,only
from r633_closed_scalar_response_posterior import AFILES,GG,HFILES,LFILES,CAP,loc,weights
from r633_weak_gauss_on_closed_responses import D,GAUSS,GEOMETRY,PREVIOUS,PROFILE,RIESZ,TINY,read_json,regular_value

UP=D('1.000006')
BAND=D(1062)
WEAK='d822b69c41de3df2c3c28a93b96671ceb2d0c0a4e4c57760c0bdf857552316d8'
TAPE='68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868'


def coefficients(root,nodes,W,include_peak=False):
    with gzip.open(only(root/'geo','full-material-coefficient-budgets.json.gz',GEOMETRY),'rt') as f:
        rows=json.load(f)
    if not np.array_equal(rows['nodes'],nodes):raise ValueError('wrong material coefficient mesh')
    energy=only(root/'features','energies.bin',TAPE).read_bytes()
    if energy[:8]!=b'MEREN001':raise ValueError('incorrect bank header')
    bank=np.frombuffer(energy,dtype='<f8',offset=8).reshape(4119,12)
    tail=2*D(260)*np.exp(-D('.07158')*709)/(1-np.exp(-D('.07158')))*UP
    comp=11*bank[:,8:12].astype(D)+2*tail
    if np.any(comp<0):raise ValueError('invalid compression')
    out=[]
    for i,row in enumerate(rows['rows']):
        B,G=row['B'],row['G']
        l,r=nodes[i:i+2];h=D(r)-D(l)
        ds,du,iw=map(D,(G['ds'],G['du'],max(B['iw'],G['iw'])))
        u=D(max(B['u'],G['u']));w=D(min(1.726,G['w']*float(UP)))
        J=min(D('2.090'),D(G['J'])*UP); inv=min(1/D('.242'),D(G['J'])/D(G['amin'])*UP)
        dw=D('2.001e-6');dc=D('1.001e-5');dm=D('1.801e-5');dx=D('.010301')
        if l>=nodes[0]+2.**-16 and r<=nodes[-1]-2.**-16:
            gd=dict(G,iw=float(iw),u=float(u))
            v,p,a,ss,st,aa=(np.asarray(row['jets'],dtype=D)+np.asarray(held_jets(0.,gd,1.715475e-7)[:6],dtype=D))*UP+TINY
            dw=min(dw,(2*v+ds*(D('1.54')**2+D('.72')**2)+(1+ds)*((D('3.08')+p)*p+(D('1.44')+a)*a))*UP+TINY)
            dc=min(dc,(ds*(D(B['C'])+1)+(1+ds)*(aa+du*iw*(D('1.54')+p)))*UP+TINY)
            dm=min(dm,(ds*D(B['M'])+(1+ds)*(st+du*iw*(D('.72')+a)))*UP+TINY)
            dx=min(dx,(ds*(D(B['X'])+1)+(1+ds)*(ss+du*iw*(D('1.54')+p)))*UP+TINY)
        dj=D('1.501')*dw/min(W[i],max(D('.612'),D(B['Wmin'])))**D('2.5')
        dd=min(D(G['dA']),J*dc+D(B['C'])*dj)
        ds0=min(D(G['dE']),J*dm+D(B['M'])*dj)
        raw=min(D(G['dD']),J*dx+D(B['X'])*dj)
        K=D(B['K']);X=min(D('8.206'),D(B['X'])*UP);M=min(D('1.475'),D(B['M'])*UP)
        dk=(1+ds)*(2502*D('8.450e-13')*int(G['active'])+iw**2*D('1.715475e-7')*int(G['shell']))+ds*K
        typed=X*dj+J*inv*((2*M+dm)*dm+(K+dk)*dw+dk*D('7.278')+X*dc+D('1.886e-9'))
        area,peak=map(D,row['F'][:2]); rms=min(peak,np.sqrt(area*peak/h)*UP+TINY)
        off=r<=4.29 or l>=7.11;on=l>=4.54 and r<=6.86
        def full(F):
            if off:return raw
            return min(raw+J*inv*F,typed if on else max(raw,typed))
        ghigh=full(rms);glow=full(min(peak,7*rms))
        # Derivatives of 1/C on the support of chi. Across every radial collar
        # the weak identity C_tau=M_theta+u(X-C)-Kp uses the actual C2 field.
        it=inv**2*(D('1.476')/D('.005')+u*(X+dx+D(B['C'])+dc)+D(G['K'])*D('1.54')*w)
        ia=1/(D('.005')*D('.242'))
        ramp=D('8.1')*int(not off and not on)
        vF=3*w*w*J*min(peak,7*rms)/W[i]
        row=(dd,ds0,raw,ghigh,glow,vF,inv,it,ia,ramp,1-int(off),u,iw)
        out.append(row+(full(peak),) if include_peak else row)
    return np.array(out,dtype=D)*UP+TINY,comp*UP+TINY


def choices(nodes,c):
    h=np.diff(nodes.astype(D))
    raw,high,low=c[:,2:5].T
    # Exact piecewise-linear binary nodal selector. Both adjacent cells must
    # prefer the split. This prevents spilling a weak part onto a costly neighbor.
    chosen=(raw<np.minimum(high,low))&(h>D('1e-6'))&(c[:,10]>.5)
    ends=np.r_[0,np.logical_and(chosen[1:],chosen[:-1]).astype(D),0]
    lo,hi=np.minimum(ends[:-1],ends[1:]),np.maximum(ends[:-1],ends[1:])
    def blend(a):
        return ((1-lo)*a+hi*raw)*UP+TINY
    return blend(high),blend(low),hi,abs(np.diff(ends))/h


def taper(nodes):
    # Only the low response requires a vanishing extension across the polar
    # cuts. A nodal taper of half-width .01 is exactly continuous there.
    d=nodes.astype(D)
    f=np.asarray(np.minimum(1,np.minimum(d-d[0],d[-1]-d)/D('.01')),dtype=float).astype(D)
    if f[0]!=0 or f[-1]!=0 or np.min(f)<0:raise ValueError('wrong endpoint taper')
    return np.maximum(f[:-1],f[1:]),1-np.minimum(f[:-1],f[1:]),abs(np.diff(f))/np.diff(d)


def weak_forms(bounds,c,W,sel,dsel,eta,deta):
    # bounds=(height, radial derivative, angular derivative, derivative in tau
    # of H_theta/w^2, derivative in theta of H_theta/w^2, H_theta/w^2).
    val,p,a,zt,za,z=bounds.T
    inv,it,ia,cr,chi=c[:,6:11].T
    beta=3*eta*val/W
    bt=3*(deta*val+eta*p)/W+60*beta/W
    ba=3*eta*a/W+60*beta/W
    alpha=sel*chi*z*inv
    at=(dsel*chi+sel*cr)*z*inv+sel*chi*(zt*inv+z*it)
    aa=sel*chi*(za*inv+z*ia)
    mat=np.zeros((len(c),3,3),dtype=D)
    mat[:,0,0]=BAND*alpha+beta
    mat[:,0,1]=at
    mat[:,0,2]=bt
    mat[:,1,1]=BAND*alpha+aa+beta
    mat[:,1,2]=ba
    mat[:,2,1]=alpha
    mat[:,2,2]=beta
    return mat*UP+TINY


def high_bounds(H,c,wm):
    u=c[:,11]
    v,p,a=H[:,:3].T
    return np.column_stack((v,wm*p,wm*a,H[:,4]+u*H[:,7],H[:,5]+u*H[:,6],H[:,7]))*UP+TINY


def low_bounds(en,h,c):
    # Real scalar P6 on each element in the 355 ordinary cosines. Legendre
    # Christoffel <=49/h and sum 1/m_j=709 cover the absolute value on every
    # time and angle. The same bound applies separately to all first derivatives.
    p,a,v=(7*np.sqrt(D(709)/h)[:,None]*en).T
    iw=c[:,12];u=c[:,11]
    return np.column_stack((v,p,a,iw**2*(BAND*p+2*u*a),iw**2*BAND*a,iw**2*a))*UP+TINY


def weak_operator(A,w):
    m=A/np.sqrt(w[:,None,:])
    f=np.sqrt(np.sum(m*m,axis=(1,2)))
    ng=np.sqrt(np.max(np.sum(m,axis=1),axis=1)*np.max(np.sum(m,axis=2),axis=1))
    return GAUSS*np.max(np.minimum(f,ng))*UP+TINY


def weak_pair(A,en):
    v=np.einsum('eij,ej->ei',A,en)
    return GAUSS*np.sqrt(np.sum(v*v))*UP+TINY


def dot_round(rows,en,h):
    rad=7*en[:,2]/np.sqrt(h)
    modal=np.column_stack((rad,rad,*[np.sqrt((2*k+1)*h)*en[:,0]/2 for k in range(1,6)]))
    return D('6e-12')*np.sum(rows*modal)*UP+TINY


def run(root,out):
    prev=read_json(root/'prev','physical-closed-scalar-posterior.json',PREVIOUS)
    rb=read_json(root/'riesz','complete-weighted-material-riesz.json',RIESZ)
    prior=read_json(root/'weak','weak-gauss-on-the-closed-meridian.json',WEAK)
    with loc(root/'weights','installed-weights.npz',WEIGHTS) as f:nodes=f['nodes']
    with loc(root/'collar','joined-closed-wave-physical-jets.npz',PROFILE) as f:
        if not np.array_equal(f['nodes'],nodes) or f['physical'].shape!=(4119,5,8,2):raise ValueError('wrong field')
        prof=f['physical'][:,0].astype(D)
    h,reg,wm,W=regular_value(root,nodes)
    c,comp=coefficients(root,nodes,W)
    gh,gl,sh,ds=choices(nodes,c)
    et,ce,de=taper(nodes)
    hg=[];hn=[]
    for di,pin in zip(('sn','ns'),HFILES):
        with loc(root/'high',di+'-closed-material-flux.npz',pin) as f:
            if not np.array_equal(f['nodes'],nodes):raise ValueError('different flux nodes')
            # H has retained synthesis orders 0..1062. The cubic coefficient
            # has orders 0..708, so their product has order <=1770<4096/2;
            # discarded H frequencies cannot enter retained orders 0..354 on
            # this finite model. Full true-minus-model uses every H frequency.
            # C++ quadrant-reduced twiddles have error <4e-15. With six real
            # roundings on a complex multiply/add each normalized two-branch
            # butterfly has induced 2-norm error <8e-15. Twelve layers give
            # <1e-13 in normalized l2. Real folding (including its Nyquist
            # term) projects onto the m_j^-1/2 moment norm with exact norm 1;
            # the floating fold, scales and Nyquist add give <3e-13.
            # A pointwise synthesis error is bounded by the same 1e-13 times
            # the sum of input moduli, by following all butterfly paths. The
            # common error in the physical grid contracts by Parseval, and its
            # exact field/abscissa variation is bounded by Frame.error.
            # The rounded four time powers, cubic evaluation, summing the <=3
            # frame contributions, real products, both Fourier transforms
            # and folded analysis all cost <3e-9 times the positive amp*sup
            # that the historical file used before multiplying by sqrt(709).
            # Signed Riesz crosses keep their original radii.
            hg.append(np.sqrt(f['fieldSlotErrorSquared'].astype(D)/709)*UP+TINY)
            hn.append(np.sqrt(np.sum(f['fieldRows'].astype(D)**2/MASS,axis=2))*UP+TINY)
    higherr=np.stack(hg,axis=-1);rowmag=np.stack(hn,axis=-1)
    halves=[]
    for i,(side,l,r) in enumerate([('south',0,2032),('north',2032,4119)]):
        with loc(root/'low',f'closed-response-{l}-{r}.npz',LFILES[i]) as f:
            e=np.sqrt(f['componentEnergy2'].astype(D));n=np.sqrt(f['nativeArithmetic2'].astype(D))
            cap=f['physicalOuterHalfNorm'][i].astype(D);ar=f['selfArithmetic'].astype(D)
        with loc(root/'active',side+'-two-active-native-rows.npz',AFILES[i]) as f:
            ac=np.sqrt(f['activeArithmeticSquared'].astype(D))+np.sqrt(f['activeMaterialSquared'].astype(D))
        halves.append((side,l,r,e,n,cap,ar,ac))
    result={}
    for key,j,v,w in weights(root,nodes):
        av=abs(v);size=v@v;H=high_bounds(prof@av,c,wm)
        HB=weak_forms(H,c,W,sh,ds,1,0)
        high=components(H[:,[1,2,0]]*np.sqrt(h[:,None]),c,comp,gh,np.sum(reg,axis=1))
        he=higherr@av
        cc=np.asarray(prev['parameterCoordinates'],dtype=D)
        # Original high-row radii are already in each ray's complete physical
        # borders. Reconstruct the scalar center from the same actual six rows.
        old=prev['rows'][key];o=old['originalBorders']
        pc=cc[:,:2]@v;bc=cc[:,2:]@v
        act=-(np.asarray(o['pi']['center'],dtype=D)@pc+bc@np.asarray(o['gamma']['center'],dtype=D))
        aerr=np.asarray(o['pi']['radius'],dtype=D)@abs(pc)+abs(bc)@np.asarray(o['gamma']['radius'],dtype=D)
        centers=act;pairRad=aerr
        s2=np.zeros(2,dtype=D);ordWeak=np.zeros(2,dtype=D);zWeak=np.zeros(2,dtype=D)
        z2=np.zeros(2,dtype=D);audit=[]
        for i,(side,l,r,e,n,cap,ar,active) in enumerate(halves):
            s=slice(l,r);ww=w[s];hp=h[s];hh=high[s];ea=he[s]
            part=prev['parts'][i];centers+=v@np.asarray(part['rawK'],dtype=D)@v
            sec=[];low=[];LM=[]
            for k in range(2):
                f=4+2*k+j;en=e[:,:,f]
                LM.append(weak_forms(low_bounds(en,hp,c[s]),c[s],W[s],sh[s],ds[s],et[s],de[s]))
                low.append(components(en,c[s],comp[s],gl[s],np.sum(reg[s],axis=1)+ce[s]*c[s,5])+n[:,:,f])
            for k in range(2):
                f=4+2*k+j;en=e[:,:,f]
                ac=np.zeros_like(hh)
                if k==0:ac[:,[0,2]]=active@abs(pc)
                sem=hh+low[k]+ac
                bulk=sem+ea
                m=HB[s]+LM[k]
                ordWeak[k]=max(ordWeak[k],weak_operator(m,ww))
                theta=D('.061151')*hp
                zr=np.stack((np.ones_like(hp),theta*BAND,theta),axis=1)
                zWeak[k]=max(zWeak[k],GAUSS*np.max(np.sqrt(np.sum(np.einsum('eij,ej->ei',m,zr)**2,axis=1)))*UP+TINY)
                geomZ=sem[:,0]+theta*(BAND*sem[:,1]+sem[:,2])
                pp=part['prices'][key][k]
                # Reference derivative bound contains its own original Fourier
                # arithmetic and signed three-term pairing; no new FFT discount.
                z2[k]+=(D(pp['referenceDerivative'])+np.linalg.norm(geomZ)*UP+TINY)**2
                base=np.sqrt(np.sum(bulk**2/ww,axis=0))*UP+TINY
                s2[k]+=(np.linalg.norm(base)+D(pp['physicalCut']))**2
                olden=e[:,:,2*k:2*k+2]@av
                arH=dot_round(rowmag[s]@av,olden,hp)
                pairRad+=arH+np.sum((hh+ea)*en)+weak_pair(HB[s],en)
                sec.append(dict(slots=base.astype(float).tolist(),highPair=float(arH+np.sum((hh+ea)*en))))
            # The native symmetric low scalar block may be tested from either side.
            f0=4+j;f1=6+j
            sX=np.sum(low[0]*e[:,:,f1])+weak_pair(LM[0],e[:,:,f1])
            sY=np.sum(low[1]*e[:,:,f0])+weak_pair(LM[1],e[:,:,f0])
            pairRad+=min(sX,sY)+av@ar[2:,:2]@av+CAP[i]*cap[f0]*cap[f1]
            audit.append(dict(side=side,slots=sec,lowSelf=float(min(sX,sY))))
        pairRad=(pairRad+D('3e-12')*(abs(centers)+abs(act)+1))*UP+TINY
        center=v@np.mean(GG,axis=2)@v+centers
        rad=av@((GG[:,:,1]-GG[:,:,0])/2)@av+pairRad
        lo,hi=prior['rows'][key]['normalizedTrial']
        iv=[max(lo,float((center-rad)/size-D('1e-13'))),min(hi,float((center+rad)/size+D('1e-13')))]
        if iv[0]>iv[1]:raise ValueError('disjoint direct and reference dimensions')
        src=[]
        for k in range(2):
            p=prior['rows'][key]['sources'][k]
            nr=D(rb['rows'][key]['rieszCenterUpper'][k])+D(rb['rows'][key]['inputMomentArithmetic'][k])
            rr=min(D(p['ordinary']),(np.sqrt(s2[k])+ordWeak[k]+nr)*UP+TINY)
            zz=min(D(p['derivative']),(np.sqrt(z2[k])+zWeak[k])*UP+TINY)
            src.append(dict(ordinary=float(rr),derivative=float(zz),charge=float((rr*rr+18*(1+1/D('.065'))/.0998*zz*zz)*UP/size+TINY)))
        result[key]=dict(normalizedTrial=iv,charges=src,highWeak=float(weak_operator(HB,w)),weakTotal=ordWeak.astype(float).tolist(),
                         weakDerivative=zWeak.astype(float).tolist(),highComputedFFT=(np.sqrt(np.sum(he**2/w,axis=0))*UP).astype(float).tolist(),
                         geometryHigh=(np.sqrt(np.sum(high**2/w,axis=0))*UP).astype(float).tolist(),halves=audit,
                         originalBorders=o,centerDirect=float(center/size),radiusDirect=float(rad/size))
    rules=[json.loads(x) for p in (root.parent/'bk-rules').glob('*.jsonl') for x in p.read_text().splitlines()]
    if not rules:raise ValueError('missing pull identity')
    ans=dict(rows=result,rules=rules,prior=WEAK,profile=PROFILE)
    out.mkdir(exist_ok=True,parents=True);p=out/'all-principal-closed-responses.json'
    p.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+'\n')
    print('ALL_PRINCIPAL_MERIDIAN',json.dumps(result,sort_keys=True),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)


def components(en,c,comp,g,v):
    # MEREN001 stores the four native header radii before the worst exterior
    # Toeplitz conversion; each true source coefficient uses the full tail.
    dd=c[:,0]+comp[:,0];ss=c[:,1]+comp[:,1];gg=g+comp[:,2]
    p,a,h=en.T
    return np.stack((dd*p+ss*a,ss*p+gg*a,v*h),axis=1)*UP+TINY


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.root,a.out)
