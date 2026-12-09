"""Use the full raw Gauss residual on a closed field times an original material test."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

from material_terminal_all_radial_recovery import held_jets
from r623_native_reference_material_defects import MASS, WEIGHTS, only
from r633_closed_scalar_response_posterior import AFILES, GG, HFILES, LFILES, high_geometry, loc, weights

D = np.longdouble
UP = D('1.000003')
TINY = D('1e-85')
GAUSS = D('1.220e-15')
GEOMETRY = 'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
PROFILE = 'd5a47adca9f409681d5781b29122bf37e1dd66cb1e8065c424f78c959fb060f4'
TAPE = '68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868'
PREVIOUS = '632f48b7bbe35560818b76a4ab2a723dcaac8af4dd0effdb8f6763c154bec680'
RIESZ = '5a12743755515f03d3762110eeca3a3639328fcdea1976547471eff36dcaddb3'


def read_json(base, name, sha):
    return json.loads(only(base, name, sha).read_text())


def regular_value(root, nodes):
    """Pointwise true 2kJ change plus the reference potential compression."""
    f = only(root/'features', 'energies.bin', TAPE)
    with f.open('rb') as stream:
        if stream.read(8) != b'MEREN001':
            raise ValueError('missing complete physical bank headers')
        bank = np.fromfile(stream, dtype='<f8').reshape(4119,12)
    if not (np.array_equal(bank[:,0],nodes[:-1]) and np.array_equal(bank[:,1],nodes[1:])):
        raise ValueError('physical bank cells do not agree')
    with gzip.open(only(root/'geo', 'full-material-coefficient-budgets.json.gz', GEOMETRY),'rt') as stream:
        data = json.load(stream)
    if not np.array_equal(data['nodes'],nodes):
        raise ValueError('wrong R607 geometry')
    h = np.diff(nodes.astype(D))
    rate = np.zeros((len(h),3),dtype=D)
    wmax = np.zeros(len(h),dtype=D)
    wfloor = np.zeros(len(h),dtype=D)
    # Complete signed angular convolution. The larger negative-band potential
    # strip bound 260 also covers the positive-wing strip bound 130.
    tail = 2*D(260)*np.exp(-D('.07158')*709)/(1-np.exp(-D('.07158')))*UP
    for e, row in enumerate(data['rows']):
        B,G = row['B'],row['G']
        w0 = min(D('1.726'),D(B['w'])*UP)
        w1 = min(D('1.726'),D(G['w'])*UP)
        wmax[e] = w1
        wfloor[e] = max(D('.612'),D(G['W'])/UP)
        floor = min(wfloor[e],max(D('.612'),D(B['Wmin'])/UP))
        ds = D(G['ds'])
        dw = D('2.001e-6')
        if nodes[e]>=nodes[0]+2.**-16 and nodes[e+1]<=nodes[-1]-2.**-16:
            g = dict(G, iw=max(G['iw'],B['iw']), u=max(G['u'],B['u']))
            v,p,a = (np.asarray(row['jets'][:3],dtype=D)
                    +np.asarray(held_jets(0.,g,1.715475e-7)[:3],dtype=D))*UP+TINY
            dw = min(dw,(2*v+ds*(D('1.54')**2+D('.72')**2)
                     +(1+ds)*((D('3.08')+p)*p+(D('1.44')+a)*a))*UP+TINY)
        j = min(D('2.090'),D(G['J'])*UP)
        dj = D('1.501')*dw/floor**D('2.5')
        dk = D(2502)*D('8.450e-13')*int(G['active'])*max(w0,w1)**2
        dk += D('1.715475e-7')*int(G['shell'])
        kb = min(D('14.641'),w0*w0*D(B['K'])*UP)
        rate[e] = (2*j*dk,2*kb*dj,11*D(bank[e,11])+2*tail)
    return h, rate*UP+TINY, wmax, wfloor


def multiplier(jets, wmax, W):
    # Physical, undeformed real material angle. The last two columns of jets
    # bound H_tau/w and H_theta/w. The actual geometry gives both |dW|<60:
    # W_tau=-2(pX+v_theta M), W_theta=-2(pM+v_theta C), with |p|/w<1.541,
    # |v_theta|/w<.721, w<1.726, |X|<8.218, |M|<1.477 and |C|<12.253.
    m = 3*jets[:,0]/W
    mt = 3*wmax*jets[:,1]/W+60*m/W
    ma = 3*wmax*jets[:,2]/W+60*m/W
    return np.stack((m,mt,ma),axis=1)*UP+TINY


def operator(mult,w):
    """Upper bound the 3x3 multiplier norm, including both physical derivatives."""
    a,b,c=mult.T
    r=np.sqrt(w)
    # A Frobenius upper and the induced 1/infinity upper are independent.
    x,y,z,u,v=a/r[:,0],a/r[:,1],a/r[:,2],b/r[:,2],c/r[:,2]
    frob=np.sqrt(x*x+y*y+z*z+u*u+v*v)
    induced=np.sqrt(np.maximum.reduce((x,y,z+u+v))*np.maximum.reduce((x+u,y+v,z)))
    return np.max(np.minimum(frob,induced))*UP+TINY


def pair_fee(mult, energy):
    a,b,c=mult.T
    t,s,h=energy.T
    return GAUSS*np.sqrt(np.sum((a*t+b*h)**2+(a*s+c*h)**2+(a*h)**2))*UP+TINY


def run(root,out):
    old=read_json(root/'prev','physical-closed-scalar-posterior.json',PREVIOUS)
    first=read_json(root/'riesz','complete-weighted-material-riesz.json',RIESZ)
    with loc(root/'weights','installed-weights.npz',WEIGHTS) as f:
        nodes=f['nodes']
    with loc(root/'collar','joined-closed-wave-physical-jets.npz',PROFILE) as f:
        if not np.array_equal(f['nodes'],nodes) or f['physical'].shape!=(4119,5,8,2) or f['sigma'][0]!=0:
            raise ValueError('full closed sphere real profile required')
        profile=f['physical'][:,0,:3,:].astype(D)
    h,rate,wmax,W=regular_value(root,nodes)
    cc=np.array(old['parameterCoordinates'],dtype=D)
    sections=[]
    for i,(side,a,b) in enumerate([('south',0,2032),('north',2032,4119)]):
        G=high_geometry(root,side,nodes,a,b)
        er=[]
        for di,pin in zip(('sn','ns'),HFILES):
            with loc(root/'high',di+'-closed-material-flux.npz',pin) as f:
                er.append(np.sqrt(f['fieldSlotErrorSquared'][a:b].astype(D)))
        with loc(root/'low',f'closed-response-{a}-{b}.npz',LFILES[i]) as f:
            low,arith,en=[np.sqrt(f[k].astype(D)) for k in ('actualCoefficient2','nativeArithmetic2','componentEnergy2')]
        with loc(root/'active',side+'-two-active-native-rows.npz',AFILES[i]) as f:
            act=np.sqrt(f['activeArithmeticSquared'].astype(D))+np.sqrt(f['activeMaterialSquared'].astype(D))
        sections.append((slice(a,b),G,np.stack(er,axis=-1),low,arith,en,act))
    rows={}
    for key,j,v,w in weights(root,nodes):
        av=abs(v);size=v@v;lim=profile@av
        M=multiplier(lim,wmax,W)
        weak=GAUSS*operator(M,w)
        value=np.sum(rate,axis=1)*np.sqrt(h)*lim[:,0]*UP+TINY
        f0=first['rows'][key];o0=old['rows'][key]
        scalar=[[],[]];error=D(f0['referenceTrialError'])
        bounds=[];other=[];bare=[];weakmix=[]
        for i,(sel,G,he,low,arith,en,act) in enumerate(sections):
            g=G@av; prices=old['parts'][i]['prices'][key]
            for k in range(2):
                f=4+2*k+j; test=en[:,:,f]; lc=cc[:,2*k:2*k+2]@v
                active=np.zeros_like(g)
                if not k:active[:,[0,2]]=act@abs(lc)
                reg=g.copy();reg[:,2]=value[sel]
                bulk=reg+he@av+low[:,:,f]+arith[:,:,f]+active
                comp=np.sqrt(np.sum(bulk**2/w[sel],axis=0))*UP+TINY
                cut=D(prices[k]['physicalCut']);core=D(prices[k]['internalGeometry'])
                scalar[k].append((np.sqrt(np.sum(comp**2))+cut+core)*UP+TINY)
                # Prior K' explicitly charged sum (old G_value times the
                # identical directional low energy); subtract only its lower bound.
                oldpaid=np.sum(g[:,2]*test[:,2])
                newpaid=np.sum(value[sel]*test[:,2])
                # The reference center omits internal coalescence I. Its
                # existing full B(I,test) charge is retained; deltaV(I,test)
                # uses the supported complete physical difference once more.
                inc=core*np.sqrt(np.sum(test**2*w[sel]))
                error-=oldpaid*(1-D('2e-8'))
                error+=(newpaid+inc)*UP+TINY
                if k==0:
                    bounds.append([float(x) for x in comp])
                    bare.append(float(oldpaid))
                    other.append(float(newpaid))
            # X and Y are distinct. Restrict each actual H1 product on its half;
            # the squared half norms add before the one global weak test.
            weakmix.append([pair_fee(M[sel],en[:,:,4+2*k+j]) for k in range(2)])
        error+=np.sum(np.sqrt(np.sum(np.array(weakmix,dtype=D)**2,axis=0)))*UP+TINY
        if error<=0:raise ArithmeticError('inconsistent signed value accounting')
        center=v@np.mean(GG,axis=2)@v+D(o0['referenceTrial'])
        rad=av@((GG[:,:,1]-GG[:,:,0])/2)@av+error*UP+TINY
        l=max(f0['normalizedTrial'][0],float((center-rad)/size-D('1e-13')))
        r=min(f0['normalizedTrial'][1],float((center+rad)/size+D('1e-13')))
        if l>r:raise ArithmeticError('disjoint enclosures for the fixed trial scalar')
        normal=[]
        for k in range(2):
            previously=f0['charges'][k]
            ordinary=min(D(previously['ordinary']),
                (D(f0['rieszCenterUpper'][k])+D(f0['inputMomentArithmetic'][k])+
                 np.linalg.norm(np.array(scalar[k],dtype=D))+weak)*UP+TINY)
            z=D(previously['derivative'])
            normal.append(dict(ordinary=float(ordinary),derivative=float(z),
                charge=float((ordinary**2+18*(1+1/D('.065'))/D('.0998')*z*z)/size*UP+TINY)))
        # A separate diagnostic bounds the N_A part of the already certified
        # high-high Gram. The previously certified G# is used exactly once.
        HE=np.stack((wmax*lim[:,1],wmax*lim[:,2],lim[:,0]),axis=1)*np.sqrt(h[:,None])
        rows[key]=dict(sources=normal,normalizedTrial=[l,r],trueBorders=o0['originalBorders'],
            weakHighHigh=float(pair_fee(M,HE)),rawWeakOrdinary=float(weak),referenceError=float(error*UP),
            slotBounds= bounds,oldValueOnNormal=bare,regularValueOnNormal=other,
            weakMixed=[[float(y) for y in x] for x in weakmix],
            regularValueWeighted=float(np.sqrt(np.sum(value**2/w[:,2]))*UP+TINY),
            highRegularComponents=[float(np.sqrt(np.sum((rate[:,j0]*np.sqrt(h)*lim[:,0])**2/w[:,2]))*UP+TINY) for j0 in range(3)])
    rules=[json.loads(s) for p in (root.parent/'bk-rules').glob('*.jsonl') for s in p.read_text().splitlines()]
    if not rules:raise ValueError('missing checkout record')
    ans=dict(rows=rows,rules=rules,source=PREVIOUS,riesz=RIESZ,closedProfile=PROFILE)
    out.mkdir(exist_ok=True,parents=True);p=out/'weak-gauss-on-the-closed-meridian.json'
    p.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+'\n')
    print('CLOSED_MERIDIAN_WEAK_GAUSS',json.dumps(ans,sort_keys=True),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('root',type=Path)
    ap.add_argument('out',type=Path)
    a=ap.parse_args()
    run(a.root,a.out)
