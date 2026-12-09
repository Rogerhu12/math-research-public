"""Signed weak conormals of the two actual R623 remote turning heights."""
import argparse
import ctypes
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import gauss
from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_adaptive_terminal_matrix import ENDPOINT
from r623_remote_positive_trials import INPUT, FACE, CUT, CAP

UP=1.00000002
SMALL=1.e-110
ORDER=np.arange(355,dtype=float)
FREQUENCY=3*ORDER
GREEN=.501/np.sqrt(1+FREQUENCY**2)
LENGTH=np.array([.0625 if j<4 else .04 if j<11 else .020 if j<32 else
                 .009 if j<96 else .003 if j<256 else .0015 for j in ORDER])
PADS={'south':4.e-13,'north':4.e-12}
ROBIN={'south':1.719,'north':1.399}
CUT_ERROR={'south':.00015,'north':.00012}
CUT_TRACE={'south':12294.740176,'north':486367.292887}
TRIAL={'south':'bea8929cc8cc16ca13d7a6ae8a02ba4004d66d30006d831cbc3a263c42eb8764',
       'north':'e576c208aafa283c825adf5585b4432bfdcf7d129162ffc728e3e4bcdb81e1f2'}

def real_geometry(path,side):
    found=[]
    for p in path.rglob('*.json'):
        data=json.loads(p.read_text())
        if isinstance(data,dict) and 'cases' in data and 'inputs' in data:
            found.append(data)
    if len(found)!=1:raise ValueError('expected one R614 whole positive result')
    doc=found[0]
    if (doc['inputs'].get('candidateSHA256')!='6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6' or
        doc['inputs'].get('allowanceSHA256')!='753a7cefa312b5a658b050c5b5f5a9b31d29e5200eee9b96499c19e598f647fd'):
        raise ValueError('wrong candidate geometry')
    summary=doc['cases']['actual']['summary']
    whole=summary[:2] if side=='south' else summary[2:]
    if len(whole)!=2:raise ValueError('missing middle or polar positive region')
    mx=lambda key:max(row[key] for row in whole)*UP+SMALL
    floor=.6443 if side=='south' else 1.1245
    J=floor**(-1.5)*UP
    ratio=1.501*mx('dW')/floor
    # R590 actual R497 bounds |MJ|<.421, |XJ|<2.061 and |2kJ|<64.
    # The compact control is zero on both entire positive intervals.
    dk=1.726**2*(2500*8.449e-13+1e-10)*UP
    changes=np.array([mx('dD'),J*mx('dM')+.421*ratio,
        J*(mx('dX')+mx('F')/(.5506 if side=='south' else .4723))+2.061*ratio,
        2*J*dk+64*ratio+3*1.726**2*J*mx('F')/floor])
    if np.any(changes<0) or np.any(changes>np.array([.002,.029,.02,.09])):
        raise ValueError(('unusable physical bounds',changes))
    return changes*UP+SMALL


def analyse(fft,grid,odd):
    # The exact samples are respectively even or odd before directed errors.
    n=fft.n
    coeff=2*grid[:,:n//2].copy()
    coeff[:,0]=0. if odd else grid[:,0]
    out=fft.grid(coeff,int(odd))[:,:355]
    if not odd:out+=grid[:,n//2,None]*((-1.)**ORDER)[None,:]
    out/=n;out[:,1:]*=math.sqrt(2.)
    return out


def body(bank,nodes,counts,starts,values,side,change,lib):
    gx,gw=gauss(4)
    face=FACE[side]; orient=1. if side=='south' else -1.
    edges=face-orient*LENGTH; lengths=abs(face-edges); gates=np.unique(edges)
    ffts={}; energy=[]; arithmetic=[]; geometric=[]; ports=[]; portfees=[]
    norm=np.linalg.norm
    strip=np.array([157.,12.3,36.3,130.])
    tail=2*strip*np.exp(-709*.07158)/(1-np.exp(-.07158))*UP
    caps=np.sqrt(GREEN)
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        k=max(counts[i],counts[i+1])
        # The zero angular mode of cubic times the squared field is exact.
        n=max(2048,1<<int(2*k+710).bit_length())
        if n not in ffts:ffts[n]=Synthesis(lib,n)
        fft=ffts[n]
        f=np.zeros((2,k));f[0,:counts[i]]=values[starts[i]:starts[i+1]]
        f[1,:counts[i+1]]=values[starts[i+1]:starts[i+2]]
        basis=np.ones(k);basis[1:]=math.sqrt(2.)
        slope=(f[1]-f[0])/(b-a); freq=3*np.arange(k,dtype=float)
        g=fft.grid(np.stack((basis*f[0],basis*f[1],basis*slope,
                  -basis*freq*f[0],-basis*freq*f[1])),[0,0,0,1,1])
        sup=np.maximum(abs(f[0]),abs(f[1]))
        h1=1.415*np.sum(sup)*UP+SMALL
        t1=1.415*np.sum(abs(slope))*UP+SMALL
        a1=1.415*np.sum(freq*sup)*UP+SMALL
        h2=norm(sup)*UP+SMALL;t2=norm(slope)*UP+SMALL;a2=norm(freq*sup)*UP+SMALL
        left=a;row=max(0,bank.starts.searchsorted(a,side='right')-1)
        while left<b:
            hdr=bank.rows[row][0];lo,hi=hdr[:2]
            j=gates.searchsorted(left,side='right')
            right=min(b,hi,gates[j] if j<len(gates) else b)
            if not lo<=left<right<=hi: raise ValueError('bad radial overlap')
            w=right-left
            # Avoid cancellation from arithmetic on close absolute clocks.
            x=(left-a)/(b-a)+(w/(b-a))*gx
            y=((left-lo)+(left-hi))/(hi-lo)+2*(w/(hi-lo))*gx
            raw=bank.coeff(row)[:,:,:709].copy();raw[:,:,1:]*=2.
            cg=fft.grid(raw,np.broadcast_to([[0],[1],[0],[0]],(4,4)))
            D,S,G,V=np.einsum('qt,ctn->cqn',np.stack((np.ones_like(y),y,y*y,y**3),axis=1),
                               cg,optimize=True)
            B=np.sum(abs(raw),axis=(1,2))*UP+SMALL
            H=(1-x[:,None])*g[0]+x[:,None]*g[1]
            Ht=g[2]; Ha=(1-x[:,None])*g[3]+x[:,None]*g[4]
            P=-(D*Ht+S*Ha);A=-(S*Ht+G*Ha);Vh=-V*H
            energy.append(w*np.dot(gw,np.mean(P*Ht+A*Ha+Vh*H,axis=1)))
            pa=B[0]*t1+B[1]*a1; aa=B[1]*t1+B[2]*a1; va=B[3]*h1
            arithmetic.append(w*(2e-10*(pa*t1+aa*a1+va*h1)+SMALL)*UP)
            d,s,c,v=(11*np.asarray(hdr[2:6])+2*tail+change)*UP+SMALL
            geometric.append(w*(d*t2*t2+2*s*t2*a2+c*a2*a2+v*h2*h2)*UP)
            active=(edges<=left) if side=='south' else (edges>=right)
            if np.any(active):
                dist=abs(face-left)-orient*w*gx
                phi=(1-dist[:,None]/lengths)*active
                dv=(orient/lengths)*active
                PP=analyse(fft,P,False);AV=analyse(fft,A,True);VV=analyse(fft,Vh,False)
                ports.append(w*(gw@(dv*PP+phi*(VV-AV*FREQUENCY))))
                # A linear cutoff attains its maximum at an endpoint.
                ph=np.maximum(abs(1-abs(face-left)/lengths),abs(1-abs(face-right)/lengths))
                ph=(np.minimum(1.00000001,ph+1e-11))*active
                wt=caps*abs(dv);wh=caps*ph;wa=wh*FREQUENCY
                transfer=(d*t2+s*a2)*max(wt)+(s*t2+c*a2)*max(wa)+v*h2*max(wh)
                ar=2e-10*(pa*norm(wt)+aa*norm(wa)+va*norm(wh)+SMALL)
                portfees.append(w*(transfer+ar)*UP+w*SMALL)
            left=right
            if right==hi:row+=1
    if not ports: raise ValueError('empty turn trace')
    port=np.sum(ports,axis=0)
    add=2e-10*norm(caps*np.sum(abs(np.asarray(ports)),axis=0))+SMALL
    return port,math.fsum(energy),math.fsum(arithmetic),math.fsum(geometric),UP*(math.fsum(portfees)+add)

def measure(models,trial,endpoint,observations,geometry,means,shared,output):
    if digest(endpoint)!=INPUT:raise ValueError('different negative endpoint')
    with np.load(trial,allow_pickle=False) as z:
        side=str(z['side']);nodes=z['nodes'];starts=z['starts']
        counts=z['counts'];field=z['field'];root=z['rootHeight']
        cut=z['outerTrace'];ids=json.loads(str(z['bank']))
    if digest(trial)!=TRIAL[side]:raise ValueError('changed whole positive trial')
    di='ns' if side=='south' else 'sn'
    with np.load(endpoint,allow_pickle=False) as ep:native=ep[di+('_s' if side=='south' else '_n')]
    if not np.array_equal(native[:,0],root):raise ValueError('wrong prescribed turn trace')
    if (not np.all(np.diff(nodes)>0) or not np.array_equal(np.diff(starts),counts)
            or starts[0]!=0 or starts[-1]!=len(field) or not np.all(np.isfinite(field))):
        raise ValueError('invalid continuous trace data')
    i=len(nodes)-1 if side=='south' else 0
    c=len(nodes)-1-i
    if (nodes[i]!=FACE[side] or nodes[c]!=CUT[side] or
        not np.array_equal(field[starts[i]:starts[i+1]],root) or
        not np.array_equal(field[starts[c]:starts[c+1]],cut)):
        raise ValueError('changed boundary data')
    bank=CollarBank(models,nodes[0],nodes[-1])
    if len(ids)!=24 or ids!=bank.files or set(ids.values())!=set(BANK_SHA):
        raise ValueError('changed original bank')
    old=json.loads((observations/(side+'.json')).read_text())
    if old['trialEndpoint']!=ENDPOINT[side]:
        raise ValueError('wrong prior quadratic trace')
    lower=math.nextafter(float(Fraction(old['quadraticTrace']['completeOppositeQuadratic']['lower'])),-math.inf)
    change=real_geometry(geometry,side)
    port,Ec,ar,geom,fee=body(bank,nodes,counts,starts,field,side,change,
                           ctypes.CDLL(str(shared.resolve())))
    jc=np.arange(len(cut),dtype=float); jr=np.arange(len(root),dtype=float)
    hn=np.linalg.norm(root); an=np.linalg.norm(3*jr*root)
    reg=float(CAP[side]*np.dot(3*jc,cut**2))
    cap=UP*CUT_ERROR[side]*np.dot(np.sqrt(1+9*jc*jc),cut*cut)+SMALL
    pad=PADS[side]*(3*an**2+66*hn**2)*UP+SMALL
    upper=Ec+ar+geom+reg+cap+pad+2e-10*(abs(Ec)+abs(reg))+SMALL
    if upper<lower:raise ArithmeticError(('inconsistent true energy bounds',upper,lower))
    radius=math.sqrt((upper-lower)*(1+2.e-14)+SMALL)*UP
    # The compact low tent also has constant height across the strict root pad.
    fee+=PADS[side]*(3*an*np.max(FREQUENCY*np.sqrt(GREEN))+66*hn*max(np.sqrt(GREEN)))*UP+SMALL
    lengths=abs(FACE[side]-(FACE[side]-(1 if side=='south' else -1)*LENGTH))
    U=4/lengths+(3*FREQUENCY**2+66)*(lengths/3+PADS[side])+ROBIN[side]
    raw=port+(1 if side=='north' else -1)*native[:355,1]
    add=2e-14*(np.linalg.norm(np.sqrt(GREEN)*port)+np.linalg.norm(np.sqrt(GREEN)*native[:355,1]))+SMALL
    total=UP*(radius*math.sqrt(np.max(U*GREEN))+fee+add)+SMALL
    each=UP*(radius*np.sqrt(U)+(fee+add)/np.sqrt(GREEN))+SMALL
    previous=json.loads(means.read_text())
    prior=list(map(float,previous[di][side]['outerMean']))
    mr=math.sqrt(CUT_TRACE[side])*radius*UP+SMALL; mean=float(cut[0])
    bounds=[max(np.nextafter(prior[0],-np.inf),np.nextafter(mean-mr,-np.inf)),
            min(np.nextafter(prior[1],np.inf),np.nextafter(mean+mr,np.inf))]
    if bounds[0]>bounds[1]:raise ArithmeticError('disjoint actual cut means')
    s0,n0=previous[di]['south']['outerMean'],previous[di]['north']['outerMean']
    if side=='south':s0=bounds
    else:n0=bounds
    signedG1=[np.nextafter(float(s0[0])-float(n0[1])-2e-16,-np.inf),
              np.nextafter(float(s0[1])-float(n0[0])+2e-16,np.inf)]
    output.mkdir(parents=True,exist_ok=True)
    dest=output/(side+'-complete-remote-ports.npz')
    np.savez_compressed(dest,weakPort=raw,positivePort=port,valueRadius=each,green=GREEN,
        jointGreenRadius=total,energyRadius=radius,outerMean=bounds,originalG1=signedG1,
        trialOuterMean=mean,order=ORDER.astype(int),rootHeight=root,native=native,trialSHA=digest(trial))
    res=dict(side=side,memberSHA=digest(dest),field=digest(trial),
        basis='e0=1; ej=sqrt(2) cos(3j theta); outward positive graph plus p_N or minus p_S',
        scope='true positive Poisson solution, all radial and all angular intermediate fields; physical 0..354 tested',
        exactEnergyLower=lower,exactEnergyUpper=upper,modelAnnulus=Ec,annularRound=ar,
        coefficientError=geom,coefficientFees=change.tolist(),capCenter=reg,capError=cap,constantPad=pad,
        zeroTurnEnergyRadius=radius,portModelArithmeticAndGeometry=fee,
        materialPortDualRadius=total,outerMeanCenter=mean,outerMeanEnergyRadius=mr,
        outerMeanIntersection=bounds,originalG1=signedG1)
    dest.with_suffix('.json').write_text(json.dumps(res,sort_keys=True)+'\n')
    print('FULL_PHYSICAL_POISSON_CONORMAL',json.dumps(res,sort_keys=True),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('models','trial','endpoint','observations','geometry','means','shared','output'):
        ap.add_argument(k,type=Path)
    measure(**vars(ap.parse_args()))
