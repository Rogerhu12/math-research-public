"""Continuous-state pricing of the model difference on the two literal material waves."""
import argparse
from hashlib import sha256
from io import BytesIO
import gzip
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from material_terminal_all_radial_recovery import held_jets

from r633_new_meridian_native_actions import full_rates
from r633_matched_plateau_components import rates
from r633_continuous_angular_state_prices import read, WEIGHTS, EXTRA

D=np.longdouble
UP=D('1.000002')
EPS=D('1e-85')
FEAT='a5050c589c5035ad2278057eac4135d3d8ad91a107a6a2db70308d5d45e0d67d'
MER='68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868'
TAB='e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848'
POSTTAB='fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff'
GEO='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
CLK='9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e'
SEVEN='636fa9f80f1731b6939a9a2cdf5e4a3588828ee5902e6355e70cd38780755698'
RKEY='4.79154e-10:2.1e-06:9:0.9:0.065'
directions=((1,0),(0,1),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2))


def checked(path,expected):
    b=path.read_bytes()
    if sha256(b).hexdigest()!=expected:raise ValueError(('different input',path.name))
    return b


def extract(archive,expected):
    choices=[]
    for info in archive.infolist():
        if info.file_size > 2000000: continue
        data=archive.read(info)
        if sha256(data).hexdigest()==expected: choices.append(data)
    value,=choices
    return value


def table_cost(raw,bank,nodes):
    x=np.array([json.loads(row) for row in raw.splitlines()],dtype=D)
    if x.shape!=(582,8):raise ValueError('incomplete original price table')
    ret=[]
    for i in range(len(nodes)-1):
        select=(x[:,0]<nodes[i+1]) & (x[:,1]>nodes[i])
        if not select.any():raise ValueError(('missing physical coverage',i))
        ret.append(x[select,2:6].max(axis=0)+bank[i])
    return np.array(ret)*UP+EPS


def weak_values(rows,nodes,bankfee,fb):
    # The multiplier vanishes on both cut circles and is one beyond the .01 collars.
    h=np.diff(nodes.astype(D))
    eta=np.clip(np.minimum(nodes-nodes[0],nodes[-1]-nodes)/.01,0,1).astype(D)
    if eta[0]!=0 or eta[-1]!=0 or np.max(abs(np.diff(eta))/h)>101:
        raise ValueError('invalid radial force cutoff')
    remainder=1-np.minimum(eta[:-1],eta[1:])
    result=np.zeros(len(h),dtype=D)
    for e,row in enumerate(rows):
        B,G=row['B'],row['G']
        ds=D(G['ds']);J=min(D('2.090'),D(G['J'])*UP)
        W=max(D('.612'),D(G['W'])/UP)
        baseW=max(D('.612'),D(B['Wmin'])/UP)
        wm=min(D('1.726'),D(G['w'])*UP)
        wb=min(D('1.726'),D(B['w'])*UP)
        dw=D('2.001e-6')
        if nodes[e]>=nodes[0]+2**-16 and nodes[e+1]<=nodes[-1]-2**-16:
            gd=dict(G,iw=max(G['iw'],B['iw']),u=max(G['u'],B['u']))
            v,p,a=(np.asarray(row['jets'][:3],dtype=D)+np.asarray(held_jets(0.,gd,1.715475e-7)[:3],dtype=D))*UP+EPS
            dw=min(dw,(2*v+ds*(D('1.54')**2+D('.72')**2)+(1+ds)*((D('3.08')+p)*p+(D('1.44')+a)*a))*UP+EPS)
        dj=D('1.501')*dw/min(W,baseW)**D('2.5')
        dk=D(2502)*D('8.450e-13')*int(G['active'])*max(wb,wm)**2+D('1.715475e-7')*int(G['shell'])
        kb=min(D('14.641'),wb*wb*D(B['K'])*UP)
        area,peak=map(D,row['F'][:2])
        residual=min(peak,7*np.sqrt(peak*area/h[e])*UP)+fb[e]
        result[e]=(2*(J*dk+kb*dj)+bankfee[e,3]
                   +remainder[e]*3*wm**2*J*residual/W)*UP+EPS
    return result


def angular_plateau(rows,nodes,clock,profile,fb):
    # Compare J_A (M_A^2 + K_A W_A)/C_A with the reference J_b X_b.
    # J_A W_b is bounded through J_A W_A = 1/sqrt(W_A) for the same angle.
    cl=np.array([t['l'] for t in clock]); cr=np.array([t['r'] for t in clock])
    g2=np.array([max(map(abs,t['eta'][1])) for t in clock],dtype=D)
    price=np.full(len(rows),np.inf,dtype=D)
    for e,row in enumerate(rows):
        l,r=nodes[e:e+2]
        if l<4.54 or r>6.86 or l<cl[0] or r>cr[-1]:continue
        lo=cr.searchsorted(l,'right');hi=cl.searchsorted(r)
        if not (lo<hi and cl[lo]<=l and cr[hi-1]>=r):raise ValueError('metric clock gap')
        B,G=row['B'],row['G']
        gd=dict(G,iw=max(G['iw'],B['iw']),u=max(G['u'],B['u']))
        v,p,a,_,st,aa=(np.asarray(row['jets'],dtype=D)+np.asarray(held_jets(0.,gd,1.715475e-7)[:6],dtype=D))*UP+EPS
        s,du,iw=D(G['ds'])*UP,D(G['du'])*UP,D(gd['iw'])*UP
        dw=min(D('2.001e-6'),(2*v+s*(D('1.54')**2+D('.72')**2)+(1+s)*((D('3.08')+p)*p+(D('1.44')+a)*a))*UP+EPS)
        dc=min(D('1.001e-5'),(s*(D(B['C'])+1)+(1+s)*(aa+du*iw*(D('1.54')+p)))*UP+EPS)
        dm=min(D('1.801e-5'),(s*D(B['M'])+(1+s)*(st+du*iw*(D('.72')+a)))*UP+EPS)
        J=min(D('2.09'),D(G['J'])*UP)
        I=min(1/D('.242'),D(G['J'])/D(G['amin'])*UP)
        W=max(D('.612'),D(G['W'])/UP);Wb=max(D('.612'),D(B['Wmin'])/UP)
        dj=D('1.501')*dw/min(W,Wb)**D('2.5')
        K=D(B['K'])*UP;X=min(D('8.206'),D(B['X'])*UP);M=min(D('1.475'),D(B['M'])*UP)
        dK=s*K+(1+s)*(D('8.450e-13')*min(D(2502),g2[lo:hi].max()*iw**2)+D('1.715475e-7')*iw**2*int(G['shell']))
        # For the compact pulse all physical angular modes and the frozen carrier
        # geometry enter dc, dm, dK. Keep the reference F_b error independently.
        jw=(1+dw/W)/np.sqrt(W)
        # Native channel three is precisely J_b X_b (material_terminal_slab.on_cell).
        # The determinant identity therefore leaves one -F_b in the numerator.
        ref=D(0)
        price[e]=(X*dj+J*I*((2*M+dm)*dm+(K+dK)*dw+X*dc+fb[e])+I*jw*dK+ref)*UP+EPS
        edges=profile['edges'];m=(edges[:-1]<r)&(edges[1:]>l)
        if np.any(m) or G['shell']:
            # Split the signed pulse coefficient from the regular part of
            # K_A-K_b, using the precisely measured reference rational kernel.
            dkreg=s*K+(1+s)*D('8.450e-13')*min(D(2502),g2[lo:hi].max()*iw**2)
            ib=min(1/D('.242'),D(B['J'])/D(B['Amin'])*UP)
            jb=D(B['J'])*UP
            drift=D('7.278')*iw**2*((1+s)*I*dj+(1+s)*jb*I*ib*dc+s*jb*ib)
            pk=(np.max(profile['l1'][m,0]+profile['radius'][m,0])*UP+EPS) if np.any(m) else D(0)
            # The physical centre may have either sign. Its absolute angular
            # series controls the complete multiplier on the actual shell.
            regular=X*dj+J*I*((2*M+dm)*dm+(K+dK)*dw+X*dc+fb[e])+I*jw*dkreg+ref
            price[e]=min(price[e],(regular+D('1.715475e-7')*(drift+pk))*UP+EPS)
    return price


def source_envelopes(o):
    if o['outputSHA256']!=SEVEN:raise ValueError('different signed weak input')
    cost=np.minimum(*[np.asarray(r['halfWidth'],dtype=D)[:,:2] for r in o['budgets']])
    cost+=np.asarray(o['budgets'][0]['wholeWeighted'][:2],dtype=D)*D('3.479143e-6')*D('1.503783e-9')
    if np.max(abs(np.asarray(o['budgets'][0]['gauge'][:2])))!=0:raise ValueError('nonzero gauge on original q')
    return np.asarray(o['center'],dtype=D)[:,:2],cost*UP+EPS


def calc(inputs,weight_archive,extra_archive,energy='5.812770e-10',header_multiple=1):
    if header_multiple not in (1,11):raise ValueError('unknown native operator convention')
    if np.finfo(D).nmant<63:raise ArithmeticError('extended precision required')
    mesh=read(weight_archive,'installed-weights.npz',WEIGHTS)
    extra=read(extra_archive,'extra-physical-principal-weights.npz',EXTRA)
    nodes=mesh['nodes']
    if not np.array_equal(nodes,extra['nodes']):raise ValueError('different principal and surplus clocks')
    W=mesh['principal'].astype(D)/(2*(1+1/D('.90')))+D('4.79154174e-10')
    W[:,:2]+=extra['extra'][extra['key'].tolist().index(RKEY)].astype(D)/4
    W*=D('.999999')
    if min(W.ravel())<=0:raise ValueError('indefinite reserve')
    with ZipFile(BytesIO(checked(inputs/'features.zip',FEAT))) as archive:
        data=extract(archive,MER)
        tb=extract(archive,TAB)
    if data[:8]!=b'MEREN001':raise ValueError('unexpected wave table magic')
    b=np.frombuffer(data,dtype='<f8',offset=8).reshape(4119,12)
    if not np.array_equal(b[:,0],nodes[:-1]) or not np.array_equal(b[:,1],nodes[1:]):
        raise ValueError('different full meridian')
    tau,angle,value=b[:,2:4].astype(D),b[:,4:6].astype(D),b[:,6:8].astype(D)
    bank=b[:,8:12].astype(D)
    if np.min(b[:,2:])<0:raise ValueError('invalid upper prices')
    T=np.stack([tau,angle,value],axis=1)*UP+EPS

    geom=inputs/'full-material-coefficient-budgets.json.gz'
    rows=json.loads(gzip.decompress(checked(geom,GEO)))['rows']
    clock=json.loads(checked(inputs/'clock.json',CLK))
    phys=full_rates(geom,nodes)
    raw=checked(inputs/'original-bare-reference-force.f64','bf454715803483e5e1a4b5f4fcfbdea587e5df810c5357513312fd47c9589740')
    fb=np.frombuffer(raw,dtype='<f8').astype(D)
    if fb.shape!=(4119,) or np.any(fb<0):raise ValueError('incomplete original force')
    phi=D('2.09')/D('.242')*fb
    phys[:,2]+=phi
    phys[:,3]+=3*D('1.726')**2*D('2.09')/D('.612')*fb
    _,strong,_=rates(rows,nodes,clock,2300,3120)
    phys[2300:3121,2]=np.minimum(phys[2300:3121,2],strong+phi[2300:3121])
    with ZipFile(inputs/'compact-profile.zip') as z:
        payload=z.read('compact-material-profile.npz')
        if sha256(payload).hexdigest()!='8b2038e5ddb1c13e0555be97cb52c16e16544af8ec045f9d269ea80472beecb3':raise ValueError('different compact kernel')
        with np.load(BytesIO(payload)) as f:profile={k:f[k].astype(D) for k in ['edges','l1','radius']}
    phys[:,2]=np.minimum(phys[:,2],angular_plateau(rows,nodes,clock,profile,fb))
    # These bounds act on bilinear products of the two tested finite angular fields. Each slab
    # pays its full time interpolation and discarded angular spectrum before
    # the maximum is taken on a material element.
    denominator=1-np.exp(-D('.07158'))
    tail=2*np.array([D('2e9')]*3+[D(260)])*np.exp(-D('.07158')*709)/denominator*UP
    bankfee=(header_multiple*bank+2*tail)*UP+EPS
    cubics=json.loads(checked(inputs/'current-original-north-headers.json',
        'fcd5949bca37880497e4b0d39b668b97e963fcc9663b595533b1b83063c54575'))['rows']
    changed=[]
    for e,(left,right) in enumerate(zip(nodes[:-1],nodes[1:])):
        slabs=[t for t in cubics if t['l']<right and t['r']>left]
        if not any(t['physical'] is not None for t in slabs):continue
        if slabs[0]['l']>left or slabs[-1]['r']<right or any(x['r']!=y['l'] for x,y in zip(slabs,slabs[1:])):
            raise ValueError(('incomplete physical cubic chain',e))
        fees=[]
        for t in slabs:
            f=(header_multiple*np.array(t['header'],dtype=D)+2*tail)*UP+EPS
            if t['physical'] is not None:
                # The three principal physical errors include full interpolation
                # and angular tails. Retain the old value price independently.
                f[:3]=np.minimum(f[:3],np.array(t['physical'][:3],dtype=D)*D('1.000003')+EPS)
            fees.append(f)
        bankfee[e]=np.minimum(bankfee[e],np.max(fees,axis=0)*D('1.000003')+EPS)
        changed.append(e)
    if changed!=list(range(3167,3177)):raise ValueError(('native identities changed',changed))
    direct=(phys+bankfee)*UP+EPS
    split=direct.copy()
    split[:,3]=weak_values(rows,nodes,bankfee,fb)
    ref=table_cost(tb,bankfee,nodes)
    choices={'whole true four-slot':direct,'weak Gauss potential':split,'R596 new table + R608':ref}
    if (inputs/'selected-table.ndjson').is_file():
        choices['R596 posterior table + R608']=table_cost(checked(inputs/'selected-table.ndjson',POSTTAB),bankfee,nodes)
    cent,rad=source_envelopes(json.loads(checked(inputs/'original-test-actions.json','d0e3bd35379e16b195284f62d81697384c38906ad53b1cafa2e282ba2e67ccf3')))
    sigma=D('6.035906e-14')
    ez=D(energy)
    beta=18*(1+1/D('.065'))/D('.0998')
    kz=D('.061151')*max(np.diff(nodes.astype(D)))*np.sqrt(1+D(1062)**2)
    ep=(ez+kz*np.sqrt(beta)*sigma)*UP
    tz=ez/np.sqrt(np.tanh(D(nodes[-1])-D(nodes[0])))*UP
    out=[]
    for direction in directions:
        u=np.asarray(direction,dtype=D)
        # Both terms are norms of the same signed wave combination.
        # Taking the triangle here needs no sign hypothesis on their local cross integrals.
        q=T@abs(u)
        load=(abs(cent@u)+rad@abs(u)+abs(cent)@abs(u)*D('1e-12'))*UP+EPS
        qcut=sum(abs(u))*D('7.51e-10')
        allrows=[]
        for kind,coef in choices.items():
            a,m,g,v=coef.T
            flux=np.column_stack((a*q[:,0]+m*q[:,1],m*q[:,0]+g*q[:,1],v*q[:,2]))*UP+EPS
            ordered=kind.startswith('R596')
            gaugeWeak=D(0)
            if kind=='weak Gauss potential':
                multiplier=3/D('.612')
                derivative=3*(101/D('.612')+D(85)/D('.612')**2)
                gaugeWeak=D('1.220e-15')*D('2.292823')*(102*multiplier+derivative)*np.sqrt((q*q).sum())*ep*UP+EPS
            if ordered:
                ratio=np.sqrt(a/g)
                K=np.column_stack((a+m*ratio,g+m/ratio,v))*UP
                support=D('2.132998e-10')*np.sqrt((q*q).sum())*ep*UP
            else:support=0
            polar=(D('.00027')+(D('.00000234') if ordered else 0))*qcut*tz*UP
            for n in range(33):
                lam=D(n)/32
                M=((1-lam)*W/sigma**2+lam/ep**2)*(1-D('1e-10'))
                sq=(flux*flux/M).sum(axis=1)
                if ordered:
                    sq=np.minimum(sq,(K*q**2).sum(axis=1)*(K/M).max(axis=1)*UP)
                body=np.sqrt(sq.sum())*UP+EPS
                total=body+support+polar+gaugeWeak
                largest=np.argsort(-sq)[:8]
                allrows.append(dict(kind=kind,lambda32=n,body=float(body),supported=float(support),
                        polar=float(polar),gaussTest=float(gaugeWeak),error=float(total*UP+EPS),worst=largest.tolist(),
                        fraction=([float(x) for x in sq[largest]/sq.sum()]),
                        rawThree=[float(x) for x in np.sqrt((flux**2/M).sum(axis=0))*UP]))
        winner=min(allrows,key=lambda k:k['error'])
        lim=float((D(winner['error'])+load.max())*UP+EPS)
        out.append(dict(direction=direction,uniformBernstein=max(map(float,load)),
                    centers=(cent@u).astype(float).tolist(),halfWidths=(rad@abs(u)).astype(float).tolist(),
                    winner=winner,modelByKind={k:min((a for a in allrows if a['kind']==k),key=lambda x:x['error']) for k in choices},
                    complete=lim))
    return dict(features=FEAT,waves=MER,geo=GEO,clock=CLK,weak=SEVEN,scope='r[q] minus Delta(q,Pi6 z_h) for the same B4 pure-scalar-driven response',
        correctedScalarH1=float(ez),retainedScalarH1=float(ep),reserve=RKEY,rows=out)
