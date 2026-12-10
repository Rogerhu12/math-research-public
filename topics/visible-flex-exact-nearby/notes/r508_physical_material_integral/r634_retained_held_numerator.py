"""Compare both regular numerators while retaining the explicit held third derivative."""
import argparse, hashlib,json
from pathlib import Path
import numpy as np
import r634_outer_regular_numerator as outer
from r634_continuous_source import Scalar,Angular,field_rows,D,Ball,pos,endpoints,sha

def coefficient(V,E,m):
    w=Ball.endpoints(*m['w'])
    p3=[.00342**2,.00342,1.,2*2048*5.91]
    def field(i,j):
        v=V[j][min(i,2)].a[max(0,i-2)]
        h=1.699863e-7*p3[i]*2.32*9**j if m['on'] else 0.
        d=pos(E[:,i,j]+h)[:,None]
        return D(v+Ball(0.,float(np.max(d))),d),v
    vp,v0=field(0,0);pp,p0=field(1,0);ap,a0=field(0,1)
    w2=w*w
    wb=2*v0-(p0*p0+a0*a0)/w2
    W=2*vp-(pp*pp+ap*ap)/D(w2)
    lo,hi=endpoints(W.v);spread=float(np.max(W.d))*(1+1e-11)+1e-12
    lo=np.maximum(lo,.6299-spread);hi=np.minimum(hi,7.28+spread)
    if np.any(lo>hi):raise ArithmeticError('full source chart')
    W=D(Ball.endpoints(lo,hi),W.d)
    bLo,bHi=endpoints(wb);bLo=np.maximum(bLo,.6299-spread);bHi=np.minimum(bHi,7.28+spread)
    if np.any(bLo>bHi):raise ArithmeticError('reference chart')
    wb=Ball.endpoints(bLo,bHi)
    cc=pp/(D(w2)*W)
    h3=1.699863e-7*p3[3]*2.32
    return pos(np.max(cc.d,axis=-1)*h3),float(pos(np.max((p0/(w2*wb)).mag())*h3))
def run(core,original,out):
    assume={'r607-wave-clock.json':'c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599',
    'actual-r607-bivariate-jets.npz':'d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59',
    'meta.json':'ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b','jets.bin':'55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5'}
    if any(sha(core/k)!=v for k,v in assume.items()):raise ValueError('material input')
    model='d9b1daec519e9e53e74c58c1dcaa00877b0011a2469a04145b73ec7393895bf1'
    metrics=sorted(json.loads((core/'r607-wave-clock.json').read_text()),key=lambda m:m['l'])
    paths=sorted(original.glob('outer-regular-numerator-*.npz'));data=[]
    if len(paths)!=4:raise ValueError('incomplete outer measure')
    hashes={p.name:sha(p) for p in paths}
    original_parts=('4b1457392161fa6b9d55c0940121112470b368c537ec3e25866d6718efdb5b47','7d114224d3bd6e8a6a6691263fb220461ceb8d7ce0cf43f4949797ad4ed0017d','1616a0b6f084c569c3e5ca78f0b6bfc459ea889a6f6dd951192003880760349d','8f47ebeb97e425d380cd3b3b30710f18200737368f3a5a054700f67ce31e4a87')
    if tuple(hashes.values())!=original_parts:raise ValueError('original four parts mismatch')
    for p in paths:
        with np.load(p) as f:
            if str(f['model'])!=model or json.loads(str(f['inputs']))!=assume:raise ValueError('wrong prior price')
            data.extend(f['rows'])
    rows=np.array(sorted(data,key=lambda r:r[0]))
    if len(rows)!=7950 or len(set(rows[:,0]))!=7950:raise ValueError('incorrect outer support')
    with np.load(core/'actual-r607-bivariate-jets.npz') as f:
        node,reg,short,sl,sr,lg,low=[f[k] for k in ('nodes','regular','sleeve','sl','sr','lowGrid','low')]
    z=Scalar(core/'meta.json',core/'jets.bin');angles={n:Angular(z,n) for n in (64,128,256,512)}
    # All old unmodified weights are kept. Outside edge rows the new
    # numerator is identical to the original coefficient on the full cell.
    changed=np.array([metrics[int(j)]['edge'] for j in rows[:,1]],bool)
    price=rows[:,5].copy(); newterm=np.zeros(len(rows)); ccost=np.zeros(len(rows))
    for ix in np.unique(rows[changed,1].astype(int)):
        index=np.flatnonzero(changed&(rows[:,1]==ix));a,b=rows[index,3],rows[index,4]
        m=metrics[ix]; nn=np.searchsorted(node,a,'right')-1;kk=np.searchsorted(lg,a,'right')-1
        if np.any(b>node[nn+1]) or np.any(b>lg[kk+1]) or a.min()<m['l'] or b.max()>m['r']:raise ValueError('crossed material seam')
        E=(reg[nn]+low[kk]+(a<sl[nn])[:,None,None]*short[nn,0]+(b>sr[nn])[:,None,None]*short[nn,1])*1.000001+1e-130
        for n,g in angles.items():
            try:
                V=field_rows(g,m['i'],a.min(),b.max())
                bare=outer.bound(V,E,dict(m,edge=False))
                delta,term=coefficient(V,E,m)
            except (ArithmeticError,ValueError):
                if n==512:raise
                continue
            price[index]=pos(bare+delta);ccost[index]=delta;newterm[index]=term;break
        else:raise ArithmeticError('missing closed-angle estimate')
    # The saved material table starts strictly inside each true .0008 root collar.
    # Cover the missing pieces to and through the respective root uncertainty.
    # All source joins are included as closed one-sided intersections.
    if list(rows[[0,-1],[3,4]])!=[4.67218,6.23017]:raise ValueError('different original root faces')
    limits=((metrics[0]['l'],rows[0,3]),(rows[-1,4],metrics[-1]['r']))
    caps=[]
    for side,(l0,h0) in enumerate(limits):
        for ix,m in enumerate(metrics):
            l=max(float(l0),m['l']);h=min(float(h0),m['r'])
            if h<=l:continue
            if m['side']!=side or m['on'] or m['edge']:raise ValueError('held pulse on cap')
            faces=[l,h]
            for edges in (node,lg,sl,sr):
                faces.extend(edges[(l<edges)&(edges<h)])
            faces=np.unique(faces);a,b=faces[:-1],faces[1:]
            nn=np.searchsorted(node,a,'right')-1;kk=np.searchsorted(lg,a,'right')-1
            if np.any(b>node[nn+1]) or np.any(b>lg[kk+1]) or l<z.times[m['i']] or h>z.times[m['i']+1]:raise ValueError('root source seam')
            E=(reg[nn]+low[kk]+(a<sl[nn])[:,None,None]*short[nn,0]+(b>sr[nn])[:,None,None]*short[nn,1])*1.000001+1e-130
            for n,g in angles.items():
                try:fees=outer.bound(field_rows(g,m['i'],l,h),E,m)
                except (ArithmeticError,ValueError):
                    if n==512:raise
                    continue
                break
            else:raise ArithmeticError('missing true root angle')
            caps.extend([side,ix,aa,bb,ff,outer.root_weight(aa,bb,m['q'][0],side)] for aa,bb,ff in zip(a,b,fees,strict=True))
    caps=np.array(caps);capfees=[]
    for side,(l0,h0) in enumerate(limits):
        rs=caps[caps[:,0]==side]
        if rs[0,2]!=l0 or rs[-1,3]!=h0 or not np.array_equal(rs[1:,2],rs[:-1,3]):raise ValueError('incomplete physical root')
        capfees.append(float(pos(np.sum(rs[:,4]*rs[:,5])*(1+1e-8))))
    weights=rows[:,6];S=lambda x,keep:float(pos(np.sum(x[keep]*weights[keep])*(1+1e-8)))
    groups=[rows[:,2]==k for k in (0,1)];out.mkdir(exist_ok=True,parents=True)
    p=out/'retained-held-numerator.npz';np.savez_compressed(p,rows=rows,rootCaps=caps,changed=changed,price=price,term=newterm,coefficientError=ccost)
    result=dict(prior=hashes,partRows=len(rows),changed=int(sum(changed)),modelRow=sha(p),fees=[S(price,k) for k in groups],
                coefficientDifference=[S(ccost,k) for k in groups],explicitModelTerm=[S(newterm,k) for k in groups],
                originalFees=[S(rows[:,5],k) for k in groups],rootPieces=int(len(caps)),rootFees=capfees,rootFaces=limits,taurange=[float(rows[0,3]),float(rows[-1,4])])
    dst=out/'retained-held-numerator.json';dst.write_text(json.dumps(result,indent=2)+'\n')
    print('OUTER_REGULAR_WITH_HELD_TOP',json.dumps(result),sha(dst),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core',type=Path);ap.add_argument('original',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();run(a.core,a.original,a.out)
