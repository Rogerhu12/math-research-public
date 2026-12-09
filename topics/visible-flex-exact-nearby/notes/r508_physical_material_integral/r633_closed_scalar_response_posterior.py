"""Pair the complete smooth fields with the same four recovered low responses.

Each half keeps the original seven moments, the derivative-Riesz cross and the
four physical borders. Endpoints are assembled before the retained dual norm.
"""
import argparse
import json
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import EXTRA,MASS,MODE,RAYS,WEIGHTS,only
from r623_positive_native_material_source_prices import cutoff_trace
from r623_two_material_responses import VOLUME
from r633_closed_trial_meridian_changes import CORE,FLAT,NEG,POS,KBRIDGE,LABEL
from r633_new_meridian_native_actions import inputs

D=np.longdouble
U=D('1.000004')
TINY=D('1e-85')
HFILES=['22b440dc08c140fd0981711118cbced9d6e77186aa0c41e29954c617f49f9df6','c2f7f6747a20d3a0e5c8fa21d15b10b5b1e678eded0fa3fc9525cc5f8db3c2ea']
LFILES=['2c3171255c2f0c9dfa009126c6eae3a3a043cab703db70a4e5f88c805e72bac3','da592123129d40d40bd99198456df3655265968feb78259c4483cda34fef4609']
AFILES=['90e5fb7adfd20fefef9acd6b7bdd959e6533a394f1159e4053571639fbda7a8f','3e1b9cde659af46840e0463fa67aeaa91b1ef898f3468d8e6c7ef54f84636ea7']
HG='a95ee35ec2a8431475ab2b600506b86d09598d9409a4dc4fb3aa69de4ce0f031'
GG=np.array([[[.00068323839047,.00071819949255],[.00000190795668,.00000774147924]],
             [[.00000190795668,.00000774147924],[.00013953127287,.00014840056107]]],dtype=D)
# Both cut height and first two radial jets vanish for the new high fields.
CAP=np.array([.00015,.00012],dtype=D)
FLOOR=(4.79154174e-10,2.43e-10)

def out(x):
    return np.asarray(x,dtype=float).tolist()

def norm(x):
    return np.sqrt(np.sum(x*x,dtype=D))

def loc(base,name,sha):
    return np.load(only(base,name,sha),allow_pickle=False)

def high_geometry(base,side,nodes,start,end):
    ix=int(side=='north');rt=(1216,3159)[ix]
    with loc(base/'volume','two-negative-material-loads.npz',VOLUME) as f:
        if not np.array_equal(nodes,f['nodes']):raise ValueError('reference active mesh')
        g=np.sqrt(f['physicalCoefficientSquares'][start:end].astype(D))
    specs=[('flat',side+'-closed-positive-seven-and-forms.npz',FLAT[ix],'coefficientL2Squared'),
           ('pos',side+'-joined-positive-change.npz',POS[ix],'coefficientL2Squared'),
           ('neg',side+'-cross-group-endpoint-forms.npz',NEG[ix],'geometry'+LABEL)]
    for folder,fn,sha,k in specs:
        with loc(base/folder,fn,sha) as f:
            ids=f['cells']-start
            if not np.array_equal(nodes,f['nodes']) or min(ids)<0 or max(ids)>=end-start:
                raise ValueError('incorrect collar mesh')
            parts=np.sqrt(f[k].astype(D))
            if folder=='pos':parts[ids==rt-start]*=2
            g[ids]+=parts
    j=json.loads(only(base/'collar','four-true-turn-collars.json',KBRIDGE).read_text())['regions']
    # Delta of the new and constant old bridge. Charge both true-minus-model
    # on the entire uncertain gap: the original co-majorant covers both.
    for region in (side+'-cross-group-endpoint-forms',side+'-joined-positive-change'):
        a=j[region]
        if 'negativePadSourceSquared' in a:g[rt-start]+=2*np.sqrt(np.asarray(a['negativePadSourceSquared'],dtype=D))
        if 'positivePadSourceSquared' in a:g[rt-start]+=2*np.sqrt(np.asarray(a['positivePadSourceSquared'],dtype=D))
    return g*U+TINY

def core_delta(base,nodes):
    import gzip
    p=only(base/'geo','full-material-coefficient-budgets.json.gz','fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec')
    with gzip.open(p,'rt') as f:d=json.load(f)
    if not np.array_equal(nodes,d['nodes']):raise ValueError('geometric source mesh')
    maxima=np.zeros(4,dtype=D)
    for r in d['rows'][1216:3160]:
        G=r['G'];B=r['B'];F=D(r['F'][1]);J=D(G['J'])
        # Negative internal I is not polynomial on one material element.
        # Use only actual whole-element peak prices and the global field bounds.
        dJ=D('1.501')*D('2.001e-6')/D('.612')**D('2.5')
        dc=D('1.001e-5');dm=D('1.801e-5')
        dx=D('.010301')
        ds,iw=D(G['ds']),D(G['iw'])
        dk=2502*D('8.450e-13')*int(G['active'])*D('1.726')**2+D('1.715475e-7')*int(G['shell'])
        dv=2*(J*dk+D('14.641')*dJ)+3*D('1.726')**2*J*F/D('.612')
        coeff=[min(D(G['dA']),J*dc+D(B['C'])*dJ),
               min(D(G['dE']),J*dm+D(B['M'])*dJ),
               min(D(G['dD']),J*dx+D(B['X'])*dJ)+J*F/D('.242'),dv]
        maxima=np.maximum(maxima,coeff)
    from r607_south_physical_dtn import CollarBank
    from r623_actual_body_transfer import compression
    from r623_adaptive_cap_wave import BANK_SHA
    bank=CollarBank(base/'bank',float(nodes[1216]),float(nodes[3160]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('original negative bank required')
    bankmax=np.max([compression(row[0])[0] for row in bank.rows],axis=0)
    a,b,c,d=maxima+bankmax
    return np.array([[a,b,0],[b,c,0],[0,0,d]],dtype=D)@CORE*U+TINY

def weighted_rows(nodes,start,end,w,q,tiny):
    # Neumann split at 2032 enlarges the two independent test spaces. The
    # squared half prices thus add for one globally continuous test.
    h=np.diff(nodes[start:end+1].astype(D))
    m=h[:,None]*MASS[None,:]*(w[:,2,None]+w[:,1,None]*MODE[None,:]**2)/56
    den=np.zeros((len(h)+1,355),dtype=D);den[:-1]+=m;den[1:]+=m
    nd=np.zeros_like(den);nd[:-1]+=q[:,0];nd[1:]+=q[:,1]
    rr=np.zeros(len(h)+1,dtype=D);rr[:-1]+=tiny[:,0];rr[1:]+=tiny[:,1]
    ndn=np.sqrt(np.sum(nd**2/den,axis=1))+rr/np.sqrt(np.min(den/MASS,axis=1))
    bu=np.sqrt(np.sum(q[:,2:]**2/MASS,axis=2))+tiny[:,2:]
    bp=np.sum(bu**2*h[:,None]*np.arange(3,12,2)/(4*w[:,:1]),axis=1)
    m=len(h) if start==0 else 0
    full=np.sum(ndn**2)+np.sum(bp)
    inside=ndn.copy();inside[m]=0
    order=np.argsort(-(inside[:-1]**2+bp))[:10]
    meeting=dict(center=out(nd[m]),radius=out((rr[m]+D('3e-14')*norm(nd[m]/np.sqrt(MASS)))*U+TINY),
        denominator=out(den[m]*(1-D('2e-10'))),interior=out(np.sqrt(np.sum(inside**2)+np.sum(bp))*U+TINY),
        largest=[[int(start+i),float(inside[i]),float(np.sqrt(bp[i]))] for i in order])
    return np.sqrt(full)*U+TINY,meeting

def weights(base,nodes):
    with loc(base/'weights','installed-weights.npz',WEIGHTS) as f:
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different original W mesh')
        pri=f['principal'].astype(D)
    with loc(base/'extra','extra-physical-principal-weights.npz',EXTRA) as f:
        keys=f['key'].tolist();extra=f['extra'].astype(D)
    for rho in FLOOR:
        for i,ray in enumerate(RAYS):
            key='%g:%g:%d:%g:%g'%(rho,2.1e-6,(4,9)[i],.90,.065)
            w=pri/(2*(1+1/D('.90')))+D(rho)
            w[:,:2]+=.25*extra[keys.index(key)]
            w*=1-D('2e-9')
            if np.min(w)<=0:raise ValueError('positive ordered source resource required')
            yield key,i,ray,w

def run(side,base,dest):
    si=int(side=='north');meta,ar=inputs(base,side);lo,hi=meta['first'],meta['end'];n=hi-lo
    with loc(base/'low',f'closed-response-{lo}-{hi}.npz',LFILES[si]) as f:
        low={k:f[k] for k in f.files}
    with loc(base/'active',side+'-two-active-native-rows.npz',AFILES[si]) as f:
        act={k:f[k] for k in f.files}
    nodes=act['nodes'];h=np.diff(nodes[lo:hi+1].astype(D))
    if not np.array_equal(ar['nodes.npy'],nodes[lo:hi+1]):raise ValueError('original field and test latitudes')
    body=np.load(only(base/'bk','body.npy','2b44a7ab737a74cf4cdbfb218c93ebd96276bf0dbfe693acf584b6b53d3d6f53'),mmap_mode='r')[lo:hi]
    bm=json.loads(only(base/'bk','manifest.json').read_text())
    shape=np.asarray(np.load(only(base/'bk','assembly-radius.npy',bm['files']['assembly-radius.npy']),mmap_mode='r')[lo:hi],dtype=D)
    with loc(base/'volume','two-negative-material-loads.npz',VOLUME) as f:
        shape+=f['coefficientMomentRadius'][lo:hi]
    for folder,tag,sha,label in [('flat','-closed-positive-seven-and-forms.npz',FLAT[si],'momentRadius'),
            ('pos','-joined-positive-change.npz',POS[si],'arithmetic'),('neg','-cross-group-endpoint-forms.npz',NEG[si],'radius'+LABEL)]:
        with loc(base/folder,side+tag,sha) as f:shape[f['cells']-lo]+=f[label]
    HH=[];ZR=[];he=[];ze=[];zn=[];oldrad=[]
    for direction,pin in zip(('sn','ns'),HFILES):
        with loc(base/'high',direction+'-closed-material-flux.npz',pin) as f:
            if not np.array_equal(f['nodes'],nodes):raise ValueError('signed high mesh')
            HH.append(f['fieldRows'][lo:hi]);ZR.append(f['rieszRows'][lo:hi])
            he.append(np.sqrt(f['fieldSlotErrorSquared'][lo:hi].astype(D)))
            ze.append(np.sqrt(f['rieszSlotErrorSquared'][lo:hi].astype(D)))
            nn=f['rieszNormCenter'][lo:hi].astype(D);rad=f['rieszNormRadius'][lo:hi].astype(D)
            zn.append(nn*(1+D('4e-12'))+rad/35+TINY);oldrad.append(rad)
    HH=np.stack(HH,axis=-1);ZR=np.stack(ZR,axis=-1)
    he=np.stack(he,axis=-1);ze=np.stack(ze,axis=-1);zn=np.stack(zn,axis=-1)
    gg=high_geometry(base,side,nodes,lo,hi)
    core=core_delta(base,nodes)
    gcond=(np.arange(lo,hi)>=1216)&(np.arange(lo,hi)<3160)
    E=np.sqrt(low['componentEnergy2'].astype(D));L=np.sqrt(low['actualCoefficient2'].astype(D))
    Lnum=np.sqrt(low['nativeArithmetic2'].astype(D))
    cc=ar['parameters.npy'].astype(D)
    if not np.array_equal(cc,low['parameterCoordinates']):raise ValueError('physical coordinates changed')
    norms=low['physicalOuterHalfNorm'][si].astype(D)
    # Four genuine P6 test fields, each spent with its own radial and angular energy.
    coeff=np.concatenate((np.stack((ar['values.npy'][:-1],ar['values.npy'][1:]),axis=1),ar['interiors.npy']),axis=1)
    if coeff.shape!=(n,7,355,4):raise ValueError('incomplete five interior bubbles')
    hx=np.einsum('esji,esjk->ik',HH,coeff,dtype=D)
    arhx=D('3e-12')*np.einsum('esji,esjk->ik',abs(HH),abs(coeff),dtype=D)
    fee=arhx+np.einsum('esi,esk->ik',gg+he,E[:,:,:4])
    fee+=core.T@np.sqrt(np.sum(E[gcond,:,:4]**2,axis=0))
    Zc=np.einsum('esji,esjk->eik',ZR,coeff,dtype=D)
    Zr=D('3e-12')*np.einsum('esji,esjk->eik',abs(ZR),abs(coeff),dtype=D)+np.einsum('esi,esk->eik',ze,E[:,:,:4])
    selfc=low['selfB'].astype(D)
    ea=np.einsum('esi,esk->ik',L[:,:,:4]+Lnum[:,:,:4],E[:,:,:4])
    selfr=np.minimum(ea,ea.T)+low['selfArithmetic']+CAP[si]*np.outer(norms[:4],norms[:4])
    k0=-hx[:,:2]-hx[:,2:].T+selfc[2:,:2]
    kerr=fee[:,:2]+fee[:,2:].T+selfr[2:,:2]
    zz=np.sqrt(low['derivativeZero2'].astype(D))
    phys=np.asarray(act['metricAndCurvatureRadius'],dtype=D)
    rads=np.stack((phys[0],phys[1],np.zeros(4),np.zeros(4),act['compactRadius'],act['phaseRadius']))
    obs=np.vstack((act['center'],((-1)**si)*act['outerMean'],np.mean(act['mobius'],axis=1)*int(not si),act['compactCenter'],act['phaseCenter']))
    rads[3]=np.ptp(act['mobius'].astype(D),axis=1)*int(not si)+D('1e-25')
    pricing={};rayK={}
    for key,rayid,v,w in weights(base,nodes):
        av=abs(v);ww=w[lo:hi];sc=np.sqrt(np.sum(v*v));baseHigh=HH@np.asarray(v,dtype=float)
        G=gg@av;corew=core@av;errHigh=he@av
        op=CAP[si]*cutoff_trace(w,nodes,si)
        # Reference body is the old signed P7 weak defect plus both inner
        # pressure moments, the two positive wings and the full negative
        # shoulder. Its only missing field is the internal coalescence I.
        href=body@np.asarray(v,dtype=float)
        berror=np.sqrt(D(709))*(shape@av)+TINY
        ib=[];iberr=[];energyW=[]
        for pi in (0,2):
            test=coeff[:,:,:,pi:pi+2]@np.asarray(v,dtype=float)
            bi=np.einsum('esj,esj->',href,test,dtype=D)
            ea=np.sum(berror*np.sqrt(np.sum(test.astype(D)**2*MASS,axis=2)))
            ea+=D('2e-12')*np.einsum('esj,esj->',abs(body)@np.asarray(av,dtype=float),
                                      abs(coeff[:,:,:,pi:pi+2])@np.asarray(av,dtype=float),dtype=D)
            ea+=np.sum(G*E[:,:,4+pi+rayid])
            ib.append(bi);iberr.append(ea)
            energyW.append(np.sum(E[:,:,4+pi+rayid]**2*ww)*U+TINY)
        sy=v@selfc[2:,:2]@v;syerr=av@selfr[2:,:2]@av
        rayK[key]=dict(reference=out(sy-sum(ib)),error=out((sum(iberr)+syerr)*U+TINY),energyW=out(energyW))
        budgets=[]
        for k,p in enumerate((0,2)):
            f=4+p+rayid;lc=cc[:,p:p+2]@v
            expected=baseHigh-low['rawRows'][:,:,:,p:p+2]@np.asarray(v,dtype=float)
            plus=np.zeros_like(expected)
            if k==0:
                plus=act['rows']@np.asarray(lc,dtype=float)
            else:
                if si==0:
                    plus[0,0,0]+=lc[0];j=np.arange(355)
                    x=D(.43);wg=np.r_[D(0),(1-x*x)*j[1:]*x**(j[1:]-1)]
                    plus[-1,1]+=np.asarray(lc[1]*wg,dtype=float)
                else:plus[-1,1,0]-=lc[0]
            q=expected-plus
            # All native storage and joint floating operations are paid; the
            # source denominators use moments in plain cos, hence 1/m_j.
            scale=abs(HH)@np.asarray(av,dtype=float)+abs(low['rawRows'][:,:,:,p:p+2])@np.asarray(av,dtype=float)
            if k==0:scale+=abs(act['rows'])@np.asarray(abs(lc),dtype=float)
            else:scale+=abs(plus)
            rounderr=D('3e-13')*np.sqrt(np.sum(np.asarray(scale,dtype=D)**2/MASS,axis=2))+TINY
            # q has support on this half only. Normalize rays after prices add.
            rounderr+=low['shapeError'][:,:,p:p+2]@av
            center,meet=weighted_rows(nodes,lo,hi,ww,q.astype(D),rounderr)
            altQ=href-low['rawRows'][:,:,:,p:p+2]@np.asarray(v,dtype=float)-plus
            altScale=abs(body)@np.asarray(av,dtype=float)+abs(low['rawRows'][:,:,:,p:p+2])@np.asarray(av,dtype=float)+abs(plus)
            altRound=D('4e-13')*np.sqrt(np.sum(np.asarray(altScale,dtype=D)**2/MASS,axis=2))+berror+TINY
            altRound+=low['shapeError'][:,:,p:p+2]@av
            alt,meetAlt=weighted_rows(nodes,lo,hi,ww,altQ.astype(D),altRound)
            ac=np.zeros((n,3),dtype=D)
            if k==0:
                ae=np.sqrt(act['activeArithmeticSquared'].astype(D))+np.sqrt(act['activeMaterialSquared'].astype(D))
                ac[:,[0,2]]=ae@abs(lc)
            geom=G+L[:,:,f]+ac
            coefficientFee=D(np.sqrt(np.sum((geom+errHigh+Lnum[:,:,f])**2/ww)))
            cw=norm(corew/np.sqrt(np.min(ww[gcond],axis=0)))
            cut=op*norms[f]
            if k==0:cut+=D('.000034432437')*int(si)*abs(lc[0])*cutoff_trace(w,nodes,si)
            # The two choices a=43/100 and a=float(.43) differ by <1e-16.
            if k and not si:cut+=abs(lc[1])*D('1e-12')/np.sqrt(np.min(ww[:,2])*np.min(h)/56)
            hZ=zn@av;xl=zz[:,f]
            cZ=np.einsum('i,eik,k->e',v,Zc[:,:,p:p+2],v)
            rZ=np.einsum('i,eik,k->e',av,Zr[:,:,p:p+2],av)
            ub=hZ+xl
            # Signed three-term identity and triangle are independent.
            s2=(hZ*hZ+xl*xl-2*cZ+2*rZ+D('3e-13')*(hZ*hZ+xl*xl+2*abs(cZ)+2*rZ)+TINY)
            if np.min(s2)<0:raise ArithmeticError('inconsistent signed Riesz cross')
            zref=np.minimum(ub,np.sqrt(s2)*U+TINY)
            if k==0:
                xc=np.einsum('i,eij,j->e',lc,act['activeZeroCenter'],lc)
                xe=np.einsum('i,eij,j->e',abs(lc),act['activeZeroRadius'],abs(lc))
                zref+=np.sqrt(np.maximum(0,xc+xe)+D('3e-13')*(abs(xc)+xe)+TINY)
            theta=D('.061151')*h
            zphysical=geom[:,0]+theta*(1062*geom[:,1]+geom[:,2])
            zcore=corew[0]+np.max(theta[gcond])*(1062*corew[1]+corew[2])
            ids=np.argsort(-zref)[:16]
            budgets.append(dict(field=p,meeting=meet,alternativeMeeting=meetAlt,
                alternativeVolume=out((cut+norm((geom+Lnum[:,:,f])/np.sqrt(ww)))*U+TINY),
                directVolume=out((coefficientFee+cw+cut)*U+TINY),referenceRetained=out(center),coefficientAndArithmetic=out(coefficientFee),internalGeometry=out(cw),
                alternativeOrdinaryBeforeI=out((alt+cut+norm((geom+Lnum[:,:,f])/np.sqrt(ww)))*U+TINY),
                physicalCut=out(cut),ordinary=out((center+coefficientFee+cw+cut)*U+TINY),
                derivative=out((norm(zref+zphysical)+zcore)*U+TINY),referenceDerivative=out(norm(zref)*U),
                trueCoefficientDerivative=out(norm(zphysical)+zcore),signedRieszCross=out(np.sum(cZ)),
                signedRieszCrossRadius=out(np.sum(rZ)*U+TINY),worstDerivativeCells=[[int(lo+i),float(zref[i]),float(xl[i])] for i in ids],
                witnessMax=out(np.max(hZ)),lowMax=out(np.max(xl))))
        pricing[key]=budgets
    rules=[json.loads(s) for p in (base.parent/'bk-rules').glob('*.jsonl') for s in p.read_text().splitlines()]
    result=dict(side=side,first=lo,end=hi,coreComparison=out(core),rayK=rayK,rawK=out(k0),KRadius=out(kerr*U+TINY),highAgainstLow=out(hx),
                highLowRadius=out(fee*U+TINY),active=out(cc),observations=out(obs),observationRadius=out(rads*U+TINY),prices=pricing,rules=rules)
    dest.mkdir(exist_ok=True,parents=True)
    (dest/(side+'-material-posterior.json')).write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('CLOSED_HALF_POSTERIOR',side,{k:[(x['ordinary'],x['derivative']) for x in v] for k,v in pricing.items()},flush=True)

def collect(base,dest):
    z=[json.loads(only(base/'pieces',s+'-material-posterior.json').read_text()) for s in ('south','north')]
    cc=np.asarray(z[0]['active'],dtype=D)
    if not np.array_equal(cc,np.asarray(z[1]['active'],dtype=D)):raise ValueError('inconsistent physical borders')
    low=sum(np.array(v['observations'],dtype=D) for v in z)
    lowrad=sum(np.array(v['observationRadius'],dtype=D) for v in z)
    high=json.loads(only(base/'highrows','six-original-physical-rows-on-the-closed-directions.json',HG).read_text())
    HH=np.array(high['originalBasisCenter'],dtype=D);hr=np.array(high['originalBasisRadius'],dtype=D)
    # The native amplitudes and all scalar centers are unnormalized.
    # The pulse and the cycles row belong to the subsequent rank-one elimination.
    pi=HH[:2]-low[:2,2:];pir=hr[:2]+lowrad[:2,2:]
    ga=HH[2:4]-low[2:4,:2];gar=hr[2:4]+lowrad[2:4,:2]
    active=-(pi.T@cc[:,:2]+cc[:,2:].T@ga)
    are=pir.T@abs(cc[:,:2])+abs(cc[:,2:].T)@gar+D('1e-13')*(abs(pi.T)@abs(cc[:,:2])+abs(cc[:,2:].T)@abs(ga))+TINY
    ks=sum(np.array(y['rawK'],dtype=D) for y in z)+active
    kr=sum(np.array(y['KRadius'],dtype=D) for y in z)+are
    m=(GG[:,:,1]+GG[:,:,0])/2;g=(GG[:,:,1]-GG[:,:,0])/2
    mat=np.stack((m+ks-kr-g-D('1e-13'),m+ks+kr+g+D('1e-13')),axis=-1)
    # Actual R607 I tested on W for the UNNORMALIZED physical directions.
    ivec=INTERNAL_RETAINED
    prices={}
    for key in z[0]['prices']:
        j=int(':9:' in key)
        v=RAYS[j];av=abs(v);sc=norm(v);cn=v@ks@v;rn=av@kr@av
        alt=sum(D(y['rayK'][key]['reference']) for y in z)+v@active@v
        ai=av@are@av+sum(D(y['rayK'][key]['error']) for y in z)
        ew=np.sum([y['rayK'][key]['energyW'] for y in z],axis=0,dtype=D)
        # I itself is a single global distribution. Apply its original
        # directed price once after the two half energies have been added.
        ai+=D(ivec[key])*sum(np.sqrt(ew))
        klo=v@m@v-av@g@av+max(cn-rn,alt-ai)-D('2e-13')
        khi=v@m@v+av@g@av+min(cn+rn,alt+ai)+D('2e-13')
        if klo>khi:raise ArithmeticError(('independent scalar action intervals disjoint',key))
        rs=[]
        for i in range(2):
            q=[v0['prices'][key][i] for v0 in z]
            direct=norm(np.array([a['ordinary'] for a in q],dtype=D))
            alternate=norm(np.array([a['alternativeOrdinaryBeforeI'] for a in q],dtype=D))+D(ivec[key])
            def shared(tag,fee):
                ms=[a[tag] for a in q];den=sum(np.array(a['denominator'],dtype=D) for a in ms)
                center=sum(np.array(a['center'],dtype=D) for a in ms)
                rad=sum(D(a['radius']) for a in ms)
                joint=norm(center/np.sqrt(den))+rad/np.sqrt(np.min(den/MASS))
                return np.sqrt(joint**2+sum(D(a['interior'])**2 for a in ms))+norm(np.array([a[fee] for a in q],dtype=D))
            directJoint=shared('meeting','directVolume')*U+TINY
            altJoint=(shared('alternativeMeeting','alternativeVolume')+D(ivec[key]))*U+TINY
            ordinary=min(direct,alternate,directJoint,altJoint)*U+TINY
            derivative=norm(np.array([a['derivative'] for a in q],dtype=D))*U+TINY
            charge=(ordinary**2+18*(1+1/D('.065'))/.0998*derivative**2)/(sc**2)
            rs.append(dict(direction=('normal','transpose')[i],ordinary=out(ordinary),derivative=out(derivative),
                normalizedSquaredComparisonCharge=out(charge*U+TINY),commonNodeDirect=out(directJoint),commonNodeAlternative=out(altJoint),directOrdinary=out(direct),alternativeOrdinary=out(alternate)))
        # Two face field loads (r+s)/2,(s-r)/2. The two true field
        # functionals need not be equal; parallelogram in each common norm.
        combined=sum(D(q['normalizedSquaredComparisonCharge']) for q in rs)/2
        c=HH[4]-low[4,2:];cr=hr[4]+lowrad[4,2:]
        ph=HH[5]-low[5,:2];phr=hr[5]+lowrad[5,:2]+D('.033474298406')*abs(cc[0,:2])
        obs={}
        for name,x,y in [('pi',pi,pir),('gamma',ga,gar),('compact',c,cr),('phase',ph,phr)]:
            obs[name]=dict(center=out(x@v),radius=out((y@av)*U+TINY))
        kl=klo/(sc**2);ku=khi/(sc**2)
        prices[key]=dict(normalizedTrial=[out(kl),out(ku)],twoSources=rs,
                sourceCharge=out(combined*U+TINY),paidScalarInterval=[out(kl-combined*U-TINY),out(ku+combined*U+TINY)],
                originalBorders=obs,ray=out(v),referenceTrial=out(alt),referenceTrialError=out(ai))
    rules=sum([a['rules'] for a in z],[])
    rules.extend(json.loads(s) for p in (base.parent/'bk-rules').glob('*.jsonl') for s in p.read_text().splitlines())
    if len(rules)<3:raise ValueError('missing original physical checkout receipts')
    ans=dict(scope='Complete true scalar action on the same four physical responses. Ordinary and radial complement are paid. Four active finite coordinates and true compact phase feedback are reported separately for the ordered Schur.',
        originalTestMatrix=out(mat),lowPhysicalRows=out(low),lowPhysicalRadii=out(lowrad),signedHigh=out(HH),
        parameterCoordinates=out(cc),rows=prices,parts=z,rules=rules)
    dest.mkdir(exist_ok=True,parents=True);path=dest/'physical-closed-scalar-posterior.json'
    path.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+'\n')
    from r607_south_physical_dtn import digest
    print('TRUE_CLOSED_SCALAR_POSTERIOR',json.dumps(dict(rows=prices,originalTestMatrix=out(mat),rules=rules,memberSHA=digest(path)),sort_keys=True),flush=True)

INTERNAL_RETAINED={"2.43e-10:2.1e-06:4:0.9:0.065":0.00007104070687161502,"2.43e-10:2.1e-06:9:0.9:0.065":0.0000983944652256269,"4.79154e-10:2.1e-06:4:0.9:0.065":0.00006808076313713801,"4.79154e-10:2.1e-06:9:0.9:0.065":0.0000942946979175136}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('side',choices=('south','north','join'));p.add_argument('base',type=Path);p.add_argument('dest',type=Path)
    a=p.parse_args()
    if a.side=='join':collect(a.base,a.dest)
    else:run(a.side,a.base,a.dest)
