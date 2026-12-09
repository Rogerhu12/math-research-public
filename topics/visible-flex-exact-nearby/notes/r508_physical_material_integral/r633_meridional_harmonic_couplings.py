"""Observe the two genuine high fields on the original meridional waves and resolve the Darboux harmonic bands."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

from material_terminal_all_radial_recovery import REF_XI, REF_ETA, held_jets
from material_terminal_harmonic_transfer import bank as read_bank, output
from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA
from r623_correlated_material_tests import mode_bounds
from r623_material_probe_scalar_sources import SOURCE, POT
from r623_negative_material_loads import original_shapes
from r623_two_material_responses import VOLUME, PRICE, INCIDENT
from r628_complete_original_source_tests import parts, one, arr, modal_energy, MASS, NODE, RAW
from r628_darboux_null_test_pairings import weights, cell
from r628_full_cauchy_response import load_input
from r628_ordered_gauss_observations import row_majorants, SCALE, RHO, EXTRA, PRINCIPAL, member

UP=1.0000008
TINY=1e-130
K=3*np.arange(355)
CUT=((4.67141821484553,4.67141821484573),(6.23092033107630,6.23092033107966))
HPLUS=np.array([[.308651,1.984835],[3.905622,1.020786]])*UP
HSHA=['825e8eafbe7ae2a9da66e69da5e06fb8aef3129acc1351c43505a09d790f096a',
      'b13b69498d4ad3846fce5529056f8b978cea64b48c103a8fa652277c39e2c3f5']
# Zero-based Fourier orders. Each true derivative is measured on every band.
BREAKS=np.array([0,1,9,22,30,38,47,55,68,76,93,106,139,226,355])
BANDS=list(zip(BREAKS[:-1],BREAKS[1:]))
TWICE=set(range(9))|set(range(76,93))
GAPS=[min(abs(n-k) for n in range(l,r) for k in TWICE) for l,r in BANDS]

def checked(folder,name,sha):
    p=one(folder,name)
    with p.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=sha:raise ValueError(('input mismatch',name))
    return p

def bank_data(root,nodes):
    paths=sorted((root/'bank').rglob('rows.bin'))
    if len(paths)!=24:raise ValueError('incomplete original material tape')
    table,er=read_bank(paths,nodes)
    original=CollarBank(root/'bank',nodes[0],nodes[-1])
    if set(original.files.values())!=set(BANK_SHA):raise ValueError('wrong original bank')
    lower=np.full(4119,np.inf)
    for i,row in enumerate(original.rows):
        l,r=row[0][:2];j=np.searchsorted(nodes,l,'right')-1;k=np.searchsorted(nodes,r,'left')
        v=original.coeff(i)[3,:,0]
        # The fourth mean is exactly 2 w_b^2 K_b times the angular mean of J_b.
        minimum=(abs(v[0])*(1-2e-13)-sum(abs(v[1:]))*UP-er[j:k,3])* (1-2e-13)-TINY
        lower[j:k]=np.minimum(lower[j:k],np.maximum(0,minimum))
    if not np.isfinite(lower).all():raise ValueError('uncovered reference mean')
    return table,er,lower

def changes(row,l,r):
    b,g=row['B'],row['G']
    gd=dict(g);gd['iw']=max(g['iw'],b['iw'])*UP;gd['u']=max(g['u'],b['u'])*UP
    z,p,a,x,m,c=np.asarray(row['jets'])*UP+held_jets(0,gd,REF_XI)[:6]*UP
    ds,du,iw=g['ds'],g['du'],gd['iw'];scale=1+ds
    dx=ds*(b['X']+1)+scale*(x+du*iw*(1.54+p))
    dm=ds*b['M']+scale*(m+du*iw*(.72+a))
    dc=ds*(b['C']+1)+scale*(c+du*iw*(1.54+p))
    dw=(2*z+ds*(1.54**2+.72**2)+scale*((3.08+p)*p+(1.44+a)*a))*UP
    dj=1.501*dw/g['W']**2.5
    dk0=2502*REF_ETA*g['active']+REF_XI*iw**2*g['shell']
    dk=ds*b['K']+scale*dk0
    J=g['J']
    dd=J*dc+b['C']*dj;de=J*dm+b['M']*dj
    # At chi=1 the raw radial Hessian cancels in the angular principal symbol.
    raw=J*dx
    typed=J/.242*((2*b['M']+dm)*dm+dk*(7.278+dw)+b['K']*dw+b['X']*dc+1.886e-9)
    dg=(typed if l>=4.54 and r<=6.86 else raw if r<=4.29 or l>=7.11 else max(raw,typed))+b['X']*dj
    dv=2*g['w']**2*(dk0*J+b['K']*dj)+3*g['w']**2*row['F'][1]*J/g['W']
    # The conformal identity w_A^2 K_A=w_b^2 K_b minus the radial log-scale second derivative.
    return np.array([dd,de,dg,dv])*UP+TINY,dj*UP+TINY

def derivatives(c,h):
    # Each bubble is (P_k-P_(k-2))/(2k-1) with exact real endpoints.
    lc=np.zeros_like(c);d=c[1]-c[0]
    lc[:2]=[(c[0]+c[1])*.5,d*.5]
    for k in range(2,7):
        lc[k]+=c[k]/(2*k-1);lc[k-2]-=c[k]/(2*k-1)
    err=(abs(c[0])+abs(c[1])+2*abs(c[2:]).sum(axis=0))*3e-13+TINY
    v=abs(lc).sum(axis=0)+err
    t=(abs(d)+2*abs(c[2:]).sum(axis=0)+err)/h
    tt=(2*sum(k*(k-1)*abs(c[k]) for k in range(2,7))+err)/h**2
    fr=K[:,None]
    spec=np.stack([v,t,fr*v,tt,fr*t,fr**2*v])
    lft=(d+2*sum((-1)**(k-1)*c[k] for k in range(2,7)))/h
    rgt=(d+2*c[2:].sum(axis=0))/h
    return np.stack([spec[:,a:b].sum(axis=1)*UP+TINY for a,b in BANDS]),lft,rgt,err/h

def full_action(nodes,e,c,E,body,neg,sums,rels):
    h=nodes[e+1]-nodes[e]
    vm,dt=mode_bounds(c,h);mass=np.sqrt(MASS)[:,None]
    vm=UP*vm*mass+TINY;dt=UP*dt*mass+TINY
    for j,tag in enumerate(('sn','ns')):
        b=body[e,:,:,j]
        sums[j,0]+=np.einsum('ab,abk->k',b,c)
        sums[j,1]+=3e-9*np.einsum('ab,abk->k',abs(b),abs(c))+neg['coefficientMomentRadius'][e,:,j]@abs(c).sum(axis=1)
        rows=np.sqrt(np.maximum(0,neg['physicalCoefficientSquares'][e,:,j,None])*E)*UP
        sums[j,2]+=rows[:2].sum(axis=0);sums[j,3]+=rows[2]
        for side,(ll,rr) in enumerate(CUT):
            if not nodes[e]<ll<=rr<nodes[e+1]:continue
            delta=(rr-ll+5e-15)*UP;t=ll if side else rr
            xx=((t-nodes[e])+(t-nodes[e+1]))/h
            target=abs(np.einsum('s,sjk->jk',original_shapes([xx],h)[0][0],c))*mass+delta*dt+1e-12*vm+TINY
            data=neg[tag+('_n' if side else '_s')]
            old=neg['negativeResidual'][e,:2,:,j]
            center=(b[:2]-old).sum(axis=0)/mass[:,0]
            pad=1e-12*(1+np.sum((abs(b[:2])+abs(old))/mass.T))+TINY
            pn=np.linalg.norm(center)*UP+pad
            sums[j,1]+=(4e-13*pn+6e-15*(np.max(abs(b))+np.max(abs(old))+pn))*abs(c).sum(axis=(0,1))
            modes=np.sqrt(1+K*K)[:,None]
            if bool(side)==(tag=='sn'):
                z=PRICE['north' if side else 'south']*np.linalg.norm(target*np.sqrt(modes/.501),axis=0)
            else:
                z=data[355,0]*INCIDENT['north' if side else 'south']*np.linalg.norm(target*modes**(1/3),axis=0)+1e-13*(1+pn)*np.linalg.norm(target,axis=0)
            sums[j,4]+=UP*z
            sums[j,5]+=delta*(np.linalg.norm(center-(1 if side else -1)*data[:355,1])*UP+pad)*np.linalg.norm(dt,axis=0)
            rates=np.stack([np.linalg.norm(dt,axis=0),np.linalg.norm(K[:,None]*vm,axis=0),np.linalg.norm(vm,axis=0)])
            sums[j,6]+=(np.sqrt(neg['rootPadSquares'][e,:,j,None]*delta)*rates).sum(axis=0)*UP
    if nodes[e]<CUT[1][1] and nodes[e+1]>CUT[0][0]:
        rels[:]=np.maximum(rels,np.linalg.norm(vm,axis=0)*UP)

def core(root,out):
    n,phys,rows=load_input(one(root/'geo','all-material-real-jets.npz'),one(root/'geo','full-material-coefficient-budgets.json.gz'))
    v=arr(one(root/'waves','values.npy'),RAW)
    if not np.array_equal(arr(one(root/'waves','nodes.npy'),NODE),n):raise ValueError('different moments')
    pieces=parts((p for p in (root/'waves').rglob('summary.json') if p.with_name('interiors.npy').exists()),'interiorSha256',8)
    mat,er,vmean=bank_data(root,n)
    w=checked(root/'negative','two-negative-material-loads.npz',VOLUME)
    with np.load(w) as neg_file:neg={k:neg_file[k] for k in ('nodes','negativeResidual','rootPadSquares','coefficientMomentRadius','physicalCoefficientSquares','sn_s','sn_n','ns_s','ns_n')}
    body=np.load(checked(root/'loads','two-body.npy',SOURCE),mmap_mode='r')
    if not np.array_equal(neg['nodes'],n) or body.shape!=(4119,7,355,2):raise ValueError('inconsistent sources')
    HF=[]
    for name,sha in zip(('south-to-north','north-to-south'),HSHA):
        z=np.load(checked(root/'high',name+'-full-scalar-phase.npz',sha))
        en=z['fieldComponentSquares']
        if en.shape!=(4119,3) or np.min(en)<0:raise ValueError('bad full P7 energy')
        HF.append(np.sqrt(en)*UP+TINY)
    ps=[weights(row,physical) for row,physical in zip(rows,phys)]
    tt=np.zeros((4119,len(BANDS),6,2));jj=np.zeros((4120,len(BANDS),2))
    energies=np.zeros((4119,len(BANDS),3,2));rates=np.zeros((4119,3,2));jtail=np.zeros((4119,len(BANDS)))
    prior=None;account=np.zeros((2,7,2));sup=np.zeros(2)
    bank_tail=np.zeros((4119,len(BANDS),4))
    for lo,hi,bub in pieces:
        for i in range(lo,hi):
            l,r=n[i:i+2];h=r-l;c=np.concatenate((v[i:i+2],bub[i-lo]),axis=0)[:,:,[1,3]]
            der,val=modal_energy(c.astype(np.longdouble),np.longdouble(h))
            E=np.stack((der,K[:,None]**2*val,val))
            full_action(n,i,c,E.sum(axis=1)*UP,body,neg,account,sup)
            t,left,right,rr=derivatives(c,h);tt[i]=t
            for b,(mn,mx) in enumerate(BANDS):energies[i,b]=E[:,mn:mx].sum(axis=1)*UP+TINY
            if prior is not None:
                dx=(abs(left-prior[0])+rr+prior[1])*UP
                jj[i]=[dx[a:b].sum(axis=0)*UP+TINY for a,b in BANDS]
            prior=(right,rr)
            extra,dj=changes(rows[i],l,r)
            cs,ee=mat[i],er[i]
            # Each call is the physical +/- trigonometric convolution, integrated in time using Minkowski.
            for k in range(2):
                elm=E[:,:,k];rd,an,va=np.sqrt(elm.sum(axis=1))*UP
                rates[i,0,k]=output(cs[0],ee[0],elm[0])[355]+output(cs[1],ee[1],elm[1])[355]+extra[0]*rd+extra[1]*an
                rates[i,1,k]=output(cs[1],ee[1],elm[0])[355]+output(cs[2],ee[2],elm[1])[355]+extra[1]*rd+extra[2]*an
                rates[i,2,k]=output(cs[3],ee[3],elm[2])[355]+extra[3]*va
            g=rows[i]['G'];B=rows[i]['B'];p=ps[i]
            # The R628 gradient rectangle holds for the complete physical response.
            # Bound W(lambda)-W_A on the full R628 segment; metric drift is retained.
            zb=min(phys[i,0],math.sqrt(709*1.1)*2.538909e-9)*UP
            grad=min(.00001220*UP,math.hypot(phys[i,1],phys[i,2])*UP)
            dlog=UP*(6.506102e-15*g['g']+1.503783e-9*(7/2048)**2*g['shell'])
            shift=math.expm1(2*dlog)*UP
            dw=(2*zb+shift*(1.54**2+.72**2)+(1+shift)*(2*math.hypot(1.54,.72)+grad)*grad)*UP
            lp=min(g['W'],p['J']**(-2/3))/UP
            extraJ=dj+1.501*dw/lp**2.5
            for b,gap in enumerate(GAPS):
                k0=max(1,gap)
                bank_tail[i,b]=(2*np.sum(cs[:,k0:],axis=1)+ee)*UP+TINY
                top=p['J']
                if gap>0 and vmean[i]>0:
                    top=min(top,bank_tail[i,b,3]*B['J']/vmean[i]+extraJ)
                jtail[i,b]=UP*top+TINY
    rates=rates*UP+TINY
    account[:,3]=np.minimum(account[:,3],np.asarray(POT)[:,None]*sup[None,:])*UP
    center=account[:,0].copy()
    fullRadius=account[:,1:].sum(axis=1)*UP+abs(center)*1e-12+TINY
    sideP=np.zeros((2,2,2));negative=np.zeros((2,2));caps=np.zeros((2,2))
    for s,mask in enumerate((n[:-1]<CUT[0][1],n[1:]>CUT[1][0])):
        l2=np.sqrt((rates[mask]**2).sum(axis=(0,1)))*UP
        sideP[s]=HPLUS[s,:,None]*l2[None,:]*UP
        trace=np.sqrt(np.sum(MASS[:,None]*np.sqrt(1+K[:,None]**2)*v[0 if s==0 else -1][:,[1,3]]**2,axis=0))*UP
        # R608's true polar map differs from its diagonal |D_theta| model by less than these allowances.
        caps+=(.000091 if s==0 else .000018)*2*HPLUS[s,:,None]*trace[None,:]*UP
    for j in range(2):negative[j]=np.einsum('is,isk->k',HF[j],rates)*UP+TINY
    total=(negative+sideP.sum(axis=0)+caps)*UP+TINY
    conditional=soft_prices(root,n,rows,ps,tt,jj,jtail)
    report=dict(names=['forward','reverse'],tests=[1,3],wholeSigned=center.tolist(),wholeRadius=fullRadius.tolist(),
      wholeRadiusComponents=account[:,1:].tolist(),projectedHigh=dict(negative=negative.tolist(),south=sideP[0].tolist(),
      north=sideP[1].tolist(),bothPolars=caps.tolist(),total=total.tolist(),timesActualHighCoefficients=(6.48860e-11*np.linalg.norm(total,axis=0)*UP/SCALE).tolist()),
      conditional=conditional,gaps=GAPS,positiveWings='whole H1 response on each genuine regular Poisson wing',negativeWaves=HSHA,
      qEnergy=energies.sum(axis=0).tolist(),baselineOnly='Darboux scalar path for the original R628 direction')
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'meridional-bands-and-high-action.npz',nodes=n,breaks=BREAKS,qEnergy=energies,qJet=tt,
       qRadialJumps=jj,Jtail=jtail,physicalHighRiesz=rates,originalLinearSymbolTails=bank_tail,gaussBandGaps=GAPS)
    p=out/'two-wave-meridional-bands.json';p.write_text(json.dumps(report,allow_nan=False,sort_keys=True)+'\n')
    print('TWO_REAL_HIGH_FIELDS_ON_TWO_MATERIAL_WAVES',json.dumps({k:v for k,v in report.items() if k!='qEnergy'}),flush=True)

def soft_prices(root,n,rows,ps,qband,jump,Jtail):
    with np.load(member(root,'installed-weights.npz',PRINCIPAL)) as z:
        if not np.array_equal(z['nodes'],n):raise ValueError('different physical principal weight')
        principal=z['principal']
    key='4.79154e-10:2.1e-06:9:0.9:0.065'
    with np.load(member(root,'extra-physical-principal-weights.npz',EXTRA)) as z:
        if not np.array_equal(z['nodes'],n):raise ValueError('different directional field weight')
        extra=z['extra'][z['key'].tolist().index(key)]
    W=principal/(2*(1+1/.90))+RHO[0];W[:,:2]+=extra/4
    W=W[:,[2,0,1]]*.999999
    h=np.diff(n)
    ctrl=1.503783e-9;gamma=6.035908e-14
    pcal=1.236115e-5+3.358096e-11*31.433103+1.002192e-11*95.329815
    shell=np.asarray([bool(row['G']['shell']) for row in rows]);shell[3142:3159]=True
    base=np.zeros((4119,3,3,2));soft=base.copy()
    for i,p in enumerate(ps):
        for b,z in enumerate(qband[i]):
            big,_=cell(p,z)
            # Use the original unchanged positive enclosing coefficients for all lower-order material terms.
            # In the two Hessian derivatives of the test and its covariant mixed slot, only J multiplies all three soft fields.
            # Reassemble the signed frequency reduction without subtracting two upper bounds.
            v,t,a,tt,ta,aa=z;iw=p['iw'];u=p['u'];T=Jtail[i,b]
            m=big.copy()
            grad=iw*np.hypot(t,a);common=6*p['S']*p['B']*p['G']*grad+3*p['S']*p['B']*v
            m[1,1]=T*iw**2*(aa+u*t)+common
            m[2,2]=T*iw**2*(tt+u*t)+common
            m[1,2]=m[2,1]=T*iw**2*(ta+u*a)
            base[i]+=big;soft[i]+=m*UP
    for i in range(1,4119):
        for k in range(2):
            j=jump[i,:,k]
            x=float(np.sum(j))*min(ps[t]['iw']**2*ps[t]['J'] for t in (i-1,i))
            y=sum(float(j[b])*min(ps[t]['iw']**2*Jtail[t,b] for t in (i-1,i)) for b in range(len(BANDS)))
            for t in (i-1,i):
                fac=.5*(1063+1/(h[t]*.999999))*UP
                base[t,:,:,k]+=x*fac*np.eye(3);soft[t,:,:,k]+=y*fac*np.eye(3)
    out=[]
    for k in range(2):
        ds,ts=row_majorants(soft[:,:,:,k]*UP,W,(h+2e-13)*UP)
        df,tf=row_majorants(base[:,:,:,k]*UP,W,(h+2e-13)*UP)
        def observed(d,t):
            return (gamma*math.sqrt(np.max(t))+ (4.395e-17+ctrl*pcal)*math.sqrt(np.max(d))
                    +.0036*ctrl*math.sqrt(np.max(d[shell])))*UP+TINY
        # The same proof works on an angular projection: W, the testing D and the radial projection are radial.
        # The full h is arbitrary: the hard observed norm is a parameter for the valid three-term inequality.
        allnorm=observed(df,tf);softnorm=observed(ds,ts)
        out.append(dict(wave=(1,3)[k],allObserved=allnorm,softObserved=softnorm,halfSoft=UP*.5*softnorm**2/SCALE[k],
             halfAll=UP*.5*allnorm**2/SCALE[k],hardHardFactor=UP*.5/SCALE[k],crossFactor=allnorm*UP/SCALE[k],
             hardObservedProduct='add crossFactor * ||P_not38to46 h||_D and hardHardFactor * ||P_not38to46 h||_D^2'))
    return out

if __name__=='__main__':core(Path(sys.argv[1]),Path(sys.argv[2]))
