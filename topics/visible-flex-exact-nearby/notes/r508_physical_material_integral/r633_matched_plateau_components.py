"""Reprice complete connected components of the directed weak-selector ledger."""
import argparse, gzip, hashlib, json
from pathlib import Path
from material_terminal_all_radial_recovery import held_jets
import numpy as np

D=np.longdouble
QUAD=D('1.000006')
UP=D('1.00005')
GEO='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
CLOCK='9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e'
SUMSHA='74c5bf120673fa1f0c72761c4e9149aa6be4327dd3e704d81ef5ba30a2009c7a'
BARE='81debd364c9993d2241c7ba5fc5f1b57e687b0bb42eaa4022e5f2cc1f0782426'
def check(f,sha):
    if hashlib.sha256(f.read_bytes()).hexdigest()!=sha:raise ValueError(f)
    return f
def rates(rows,nodes,gclock,first,end):
    cl=np.array([r['l'] for r in gclock]);cr=np.array([r['r'] for r in gclock])
    g1=np.array([max(map(abs,t['eta'][0])) for t in gclock],dtype=D)
    g2=np.array([max(map(abs,t['eta'][1])) for t in gclock],dtype=D)
    count=end-first+1
    high=np.zeros(count,dtype=D);raw=high.copy();strong=high.copy()
    flag=np.zeros(count,dtype=bool)
    for ee,e in enumerate(range(first,end+1)):
        row=rows[e];G,B=row['G'],row['B']
        L,R=nodes[e:e+2]
        if G['shell'] or L<4.54 or R>6.86 or not (cl[0]<=L<R<=cr[-1]):raise ValueError('outside physical plateau')
        gd=dict(G,iw=max(G['iw'],B['iw']),u=max(G['u'],B['u']))
        if np.any(np.asarray(held_jets(0.,gd,1.715475e-7)[:6])!=0):
            raise ValueError(('the original physical pulse changes this plateau',e))
        if not G['active']:raise ValueError('unexpected inactive shape')
        l=cr.searchsorted(L,'right');r=cl.searchsorted(R)
        if not(l<r and cl[l]<=L and cr[r-1]>=R):raise ValueError('clock gap')
        s=D(G['ds']);u=D(G['du']);iw=D(max(B['iw'],G['iw']))
        v,p,a,ss,st,aa=np.array(row['jets'],dtype=D)*QUAD+D('1e-85')
        # Directly reproduce the published positive literal surcharge and
        # nodal choice, before changing the weak decomposition.
        dw=min(D('2.001e-6'),(2*v+s*(D('1.54')**2+D('.72')**2)+(1+s)*((D('3.08')+p)*p+(D('1.44')+a)*a))*QUAD+D('1e-85'))
        dc=min(D('1.001e-5'),(s*(D(B['C'])+1)+(1+s)*(aa+u*iw*(D('1.54')+p)))*QUAD+D('1e-85'))
        dm=min(D('1.801e-5'),(s*D(B['M'])+(1+s)*(st+u*iw*(D('.72')+a)))*QUAD+D('1e-85'))
        dx=min(D('.010301'),(s*(D(B['X'])+1)+(1+s)*(ss+u*iw*(D('1.54')+p)))*QUAD+D('1e-85'))
        J=min(D('2.090'),D(G['J'])*QUAD)
        I=min(1/D('.242'),D(G['J'])/D(G['amin'])*QUAD)
        W=max(D('.612'),D(G['W'])/D('1.000003'))
        dj=D('1.501')*dw/min(W,max(D('.612'),D(B['Wmin'])))**D('2.5')
        K=D(B['K']);X=min(D('8.206'),D(B['X'])*QUAD);M=min(D('1.475'),D(B['M'])*QUAD)
        eta=D('8.450e-13')
        dk=(1+s)*2502*eta+s*K
        typed=X*dj+J*I*((2*M+dm)*dm+(K+dk)*dw+dk*D('7.278')+X*dc+D('1.886e-9'))
        graw=min(D(G['dD']),J*dx+D(B['X'])*dj)
        peak=D(row['F'][1]);h=D(R)-D(L)
        rms=min(peak,np.sqrt(D(row['F'][0])*peak/h)*QUAD+D('1e-85'))
        gh=min(graw+J*I*rms,typed)
        gl=min(graw+J*I*min(peak,7*rms),typed)
        rate=min(graw+J*I*peak,typed)
        # Make the strict binary choice robust to the outward representation.
        if abs(graw-min(gh,gl))<D('1e-13')*max(graw,gh,gl):raise ValueError(('ambiguous selector',e))
        flag[ee]=graw<min(gh,gl) and h>D('1e-6')
        raw[ee]=graw*QUAD+D('1e-85')
        high[ee]=rate*QUAD+D('1e-85')
        # Strong typed determinant difference. Original R549 charts supply
        # g' and g'' on these full cells. No profile pulse or polar support here.
        du=eta*np.max(g1[l:r])*UP
        dcc=(s*(D(B['C'])+1)+(1+s)*(aa+du*iw*(D('1.54')+p)))*UP
        dmm=(s*D(B['M'])+(1+s)*(st+du*iw*(D('.72')+a)))*UP
        dkk=s*K+(1+s)*min(D(2502),np.max(g2[l:r])*iw**2*UP)*eta
        strong[ee]=(X*dj+J*I*((2*M+dmm)*dmm+(K+dkk)*dw+dkk*D('7.278')+X*dcc+D('1.886e-9')))*UP+D('1e-85')
    # Endpoints are genuinely locked zero prior nodes. Only complete old
    # components strictly inside this window can be selected for removal.
    nodesel=np.r_[False,flag[:-1]&flag[1:],False]
    starts=np.flatnonzero(np.diff(np.r_[0,nodesel,0].astype(int))==1)
    stops=np.flatnonzero(np.diff(np.r_[0,nodesel,0].astype(int))==-1)
    comps=[(a,b) for a,b in zip(starts,stops) if a>1 and b<len(nodesel)-1]
    hi=np.maximum(nodesel[:-1],nodesel[1:]);lo=np.minimum(nodesel[:-1],nodesel[1:])
    # The old strong after-pricer skips every cell with sh != 0. Both
    # boundary cells have one active node. No compact-support deletion
    # reaches a component lying entirely below original node 3120.
    for a,b in comps:
        if not np.all(hi[a-1:b]) or first+b>=3141:
            raise ValueError('old weak component was altered by another reduction')
    old=((~lo)*high+hi*raw)*QUAD+D('1e-85')
    return old,strong,comps
def reprice(phys,data_dir,out,first=2300,end=3120):
    mesh=json.load(gzip.open(check(phys/'full-material-coefficient-budgets.json.gz',GEO)))
    times=np.asarray(mesh['nodes']); clk=json.loads(check(phys/'clock.json',CLOCK).read_bytes())
    old,new,intervals=rates(mesh['rows'],times,clk,first,end)
    p=data_dir/'bare-reference-force-and-signed-stress-sectors.json'
    data=json.loads(check(p,BARE).read_bytes())
    z=np.load(check(data_dir/'complete-material-stress-sums.npz',SUMSHA))
    ws=np.load(check(phys/'installed-weights.npz','3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'))
    ex=np.load(check(phys/'extra-physical-principal-weights.npz','1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3'))
    if not np.array_equal(z['nodes'],times) or not np.array_equal(ws['nodes'],times):raise ValueError('physical mesh')
    # Directly audit all overlapping per-element angular coefficient literals
    # that the producer exported alongside its complete squared arrays.
    eligible={first+i for a,b in intervals for i in range(a-1,b)}
    observed=set()
    for r in data['rows'].values():
        for t in r['halves'][1]['prices']:
            for e,_,_,_,g,_,_,_ in t['compactSector']['largestOrdinaryCells']:
                if e in eligible:
                    if abs(old[e-first]-D(g))>D('2e-12')*abs(D(g))+D('1e-79'):
                        raise ValueError(('different original angular coefficient',e))
                    observed.add(e)
    if len(observed)<8:
        raise ValueError('insufficient original literal observations')
    boxes=[]
    for key,row in data['rows'].items():
        w=ws['principal'].astype(D)/(2*(1+1/D('.90')))+D(key.split(':')[0])
        w[:,:2]+=D('.25')*ex['extra'][ex['key'].tolist().index(key)]
        for k,side in enumerate(row['halves'][1]['prices']):
            en=np.asarray(z[f'{key}_north_{k}_energy'],dtype=D)
            ss=np.asarray(z[f'{key}_north_{k}_sums'],dtype=D)
            sectors=side['compactSector']; f=np.asarray(sectors['farSlots'],dtype=D)
            chosen=[];change=D(0)
            for a,b in intervals:
                # a..b-1 are weak NODES. Faces a-1..b-1 support this whole component.
                local=slice(a-1,b);cells=np.arange(first+a-1,first+b);off=cells-2032
                if np.any((3141<=cells)&(cells<3161)):raise ValueError('free compact block touched')
                oldslot=np.sqrt(ss[off,1])*(1-D('1e-12'))
                diff=old[local]*(1-D('1e-10'))-new[local]*UP
                # Both directions of a signed literal decrease/increase are enclosed.
                delta=diff*en[off,1]/np.sqrt(w[cells,1])
                delta=np.where(delta>=0,delta*(1-D('2e-6')),delta*D('1.0001'))
                oldslot=np.where(delta>=0,oldslot,np.sqrt(ss[off,1])*D('1.000001'))
                if np.any(delta>oldslot):raise ValueError('wrong old source accounting')
                reward=np.sum(delta*(2*oldslot-delta))-D('1e-20')
                if reward>0:
                    change+=reward*(1-D('1e-8'))
                    chosen.append([int(cells[0]),int(cells[-1])])
            f[1]=np.sqrt(f[1]**2*UP-change)*UP+D('1e-85')
            sectors['farSlots']=f.astype(float).tolist()
            boxes.append([key,k,float(change),chosen])
    if not boxes or any(item[3]!=boxes[0][3] for item in boxes) or len(boxes[0][3])!=25:
        raise ValueError('incompatible weak selector on the four physical directions')
    data['suppressedWeakComponents']=boxes
    out.write_text(json.dumps(data,sort_keys=True,allow_nan=False)+'\n')
    print('COMPONENTS',len(intervals),[(r[0],r[1],r[2],len(r[3])) for r in boxes],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('physical',type=Path);p.add_argument('data',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();reprice(args.physical,args.data,args.out)
