"""Measure one complete first weak source on the seven highest cost meridian intervals."""
import json
import math
import sys
from pathlib import Path

import numpy as np

from material_terminal_moments import Border
from r508_material_scalar import Ball
from r596_full_physical_trial_load import HASH,NAMES
from r628_correlated_meridian_model_errors import combine,unique,weighted_controls
from r628_joint_nonlinear_meridian_source import DT,O,ROUND,TINY,Series,digest,mappath,restrict,sample,shape_integrals
from r628_joint_first_weak_variation import derivative_integrals
from r628_original_meridian_stencils import bounds_at,inverse

UP=1.000000002
RHO=(4.79154174e-10,2.43e-10)
PILOT=(617,618,3392,3393)
MASS=np.where(np.arange(355),.5,1.)
MODES=3*np.arange(355)
OLD='a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff'


def clock_power(c,err,l,r,L,R):
    """Restrict the original ordinary powers of the closed symmetric interval."""
    a=((Ball(l)-L)+(Ball(r)-R))/(Ball(R)-L)
    b=(Ball(r)-l)/(Ball(R)-L)
    y=[Ball(0.)]*(len(c))
    for i,t in enumerate(c):
        aa=[Ball(1.)];bb=[Ball(1.)]
        for _ in range(i):
            aa.append(aa[-1]*a);bb.append(bb[-1]*b)
        for j in range(i+1):
            y[j]=y[j]+t*aa[i-j]*bb[j]*math.comb(i,j)
    return y,err


def clock_series(intervals,err,l,r,L,R):
    c=[]
    for lower,upper in intervals:
        midpoint=lower+(upper-lower)*.5
        rad=max(abs(midpoint-lower),abs(upper-midpoint))*UP+1e-145
        c.append(Ball(midpoint,rad))
    poly,fee=clock_power(c,err,l,r,L,R)
    co=np.zeros(O+1,DT)
    for i,t in enumerate(poly):
        if i<=O:co[i]=t.c;fee+=float(t.r)*UP
        else:fee+=float(t.mag())*UP
    return Series(co,fee*UP)


def one_stencil(k,grid,y,anchor):
    lo,hi=(0,anchor) if k<anchor else (anchor,len(grid)-1)
    if k==anchor:raise ValueError('the seven selected intervals exclude the joint averaged row')
    start=max(lo,min(k-2,hi-4));ix=np.arange(start,start+5)
    z=grid[ix]-grid[k];h=np.max(abs(z));x=z/h
    A=np.vstack([x**i for i in range(5)])
    B,E=inverse(A)
    Y=y[ix].astype(DT)-y[k].astype(DT)
    out=[]
    for m,b in [(1,1/h),(2,2/h**2)]:
        wt=B[:,m]*DT(b)
        center=np.einsum('i,ijk->jk',wt,Y)
        er=(np.einsum('i,ijk->jk',E[:,m]*abs(b)+3e-16*abs(wt),abs(Y))+
            np.einsum('i,ijk->jk',abs(wt),abs(y[ix])+abs(y[k]))*3e-18)*UP
        v=center.astype(float)
        out.append(Ball(v,np.asarray((er+abs(center-v))*UP,float)))
    # These bounds include both original solves. The second solve is not
    # needed for the dyadic-rational comparison center used here.
    return out,bounds_at(k,grid,y,anchor)


def write_trial(folder,nodes,principal,grid,anchor,y,ports,controls,first,end,starts,oldclock):
    folder.mkdir(exist_ok=True,parents=True)
    L,R=nodes[first],nodes[end]
    if L<nodes[3159] and R>nodes[3142]:raise ValueError('compact control intersects this window')
    ix0=np.searchsorted(grid,L,'right')-1;ix1=np.searchsorted(grid,R,'left')
    actual={k:one_stencil(k,grid,y,anchor) for k in range(ix0,ix1+1)}
    trial=[];guards=[]
    def en(v):return float(np.sqrt(np.sum(v*v*MASS[:47],dtype=DT)*UP)*UP+TINY)
    for k in range(ix0,ix1):
        h=Ball(grid[k+1])-grid[k]
        zz=[];gg=np.empty((3,3,3))
        (p0,q0),(e0,z0)=actual[k];(p1,q1),(e1,z1)=actual[k+1]
        for j,c in enumerate(controls):
            v0=combine(Ball(y[k]),c)
            raw=y[k+1].astype(DT)-y[k].astype(DT);dy=raw.astype(float)
            delta=combine(Ball(dy,np.asarray(UP*(abs(raw-dy)+3e-18*abs(raw)+TINY),float)),c)
            ap,bp=combine(p0,c)*h,combine(p1,c)*h
            aq,bq=combine(q0,c)*h*h,combine(q1,c)*h*h
            a=delta-ap-aq/2;b=bp-ap-aq;d=bq-aq
            co=[v0,ap,aq/2,10*a-4*b+d/2,-15*a+7*b-d,6*a-3*b+d/2]
            zz.append([[v.c.tolist(),np.broadcast_to(v.r,v.c.shape).tolist()] for v in co])
            for layer in range(3):
                ep=np.maximum(e0[layer],e1[layer])@c.mag()
                eq=np.maximum(z0[layer],z1[layer])@c.mag()
                w=float(h.mag());v=(2*w*ep+w*w*eq)*UP
                gg[layer,j]=[en((20*ep+8*w*eq)*UP),en(v*MODES[:47]),en(v)]
        trial.append([grid[k],grid[k+1],zz]);guards.append(gg.tolist())
    edges=np.unique(np.r_[nodes[first:end+1],grid[ix0:ix1+1],starts])
    eta=[combine(Ball(ports[:,0]),c)/16 for c in controls]
    kap=[combine(Ball(ports[:,1]),c) for c in controls]
    def pair(x):return [float(x.c),float(x.r)]
    meta=dict(span=[L,R],first=first,end=end,nodes=nodes[first:end+1].tolist(),
              edges=edges[(L<=edges)&(edges<=R)].tolist(),principal=principal[first:end].tolist(),
              eta=list(map(pair,eta)),kappa=list(map(pair,kap)),trial=trial,guards=guards,
              originalClock=oldclock[(oldclock[:,0]<R)&(L<oldclock[:,1])].tolist())
    (folder/'physical-trial.json').write_text(json.dumps(meta,separators=(',',':'))+'\n')


def prepare(root,out):
    rank=unique(root/'mask','retained-cell-squares.npz');cert=json.loads(unique(root/'mask','retained-cell-squares.json').read_text())
    if digest(rank)!=cert['arraySHA256']:raise ValueError('source allocation identity')
    with np.load(rank) as data:
        nodes=data['nodes'];principal=data['principal'];blocks=data['blockStarts'][:32]
    wanted=np.zeros(4119,bool)
    for i in blocks:wanted[i:i+16]=True
    precalc=[[608,624],[3168,3184],[3200,3232],[3280,3312],[3328,3360],[3392,3408],[3744,4112]]
    test=np.zeros_like(wanted)
    for i,j in precalc:test[i:j]=True
    if not np.array_equal(wanted,test):raise ValueError('different seven intervals')
    head=json.loads(unique(root/'bank','directional-head.json').read_text())
    grid=np.asarray(head['grid']);anchor=head['anchor']
    allfields=[]
    for n,h in zip(NAMES,HASH):
        f=unique(root/'five',n+'.bin')
        if digest(f)!=h:raise ValueError(f)
        allfields.append(np.fromfile(f,dtype='<f8'))
    y=np.stack([v[:-2].reshape(len(grid),47) for v in allfields],axis=-1)
    ports=np.stack([v[-2:] for v in allfields]);ctrl=weighted_controls()
    bygroup=[[],[]]
    for f in (root/'bank').rglob('border.bin'):
        with f.open('rb') as stream:magic=stream.read(8)
        if magic==b'KWB00001':bygroup[0].append(f)
        if magic==b'KWB09701' and 'spline-border-0-47935367082' not in f.parts:bygroup[1].append(f)
    if list(map(len,bygroup))!=[24,24]:raise ValueError('independent frozen channels')
    borders=[Border(bygroup[0],0,97),Border(bygroup[1],97,355)]
    ckpath=unique(root/'bank','ritz-clock.json')
    if digest(ckpath)!='f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d':raise ValueError('physical amplitude clock convention')
    oldclock=np.asarray(json.loads(ckpath.read_text()))
    starts=np.unique(np.r_[borders[0].starts,borders[1].starts,oldclock[:,0]])
    old=unique(root/'three','joined-physical-body.npy')
    if digest(old)!=OLD:raise ValueError('original physical target')
    old=np.load(old,mmap_mode='r')
    dlow=unique(root/'low','delta-physical-low-body.npy')
    dhigh=unique(root/'high','delta-physical-high-body.npy')
    dl,dh=np.load(dlow,mmap_mode='r'),np.load(dhigh,mmap_mode='r')
    if digest(dlow)!='81f234f14174265f7697e2d5da3a7efe487cc5cf0b8b373530a699bcc2543c9f' or digest(dhigh)!='a8a2c032ad2ed54707dc0619ce092431d7687693b0ca4f8ffe3d19ef99507782':raise ValueError('refined physical force identity')
    out.mkdir(exist_ok=True,parents=True)
    for ix,first in enumerate(sorted(int(x) for x in blocks)):
        folder=out/str(ix);folder.mkdir()
        keep=np.ones(16,bool)
        for p in PILOT:
            if first<=p<first+16:keep[p-first]=False
        ee=np.diff(np.r_[False,keep,False].astype(int))
        names=[]
        for a,b in zip(np.where(ee==1)[0]+first,np.where(ee==-1)[0]+first):
            name='slice-'+str(a);names.append(name)
            write_trial(folder/name,nodes,principal,grid,anchor,y,ports,ctrl,int(a),int(b),starts,oldclock)
        (folder/'windows.json').write_text(json.dumps(names))
        idx=np.arange(first,first+16)
        # Border polynomials retain their native units and eight-port signs.
        for bi,B in enumerate(borders):
            xx=np.where((B.starts<nodes[first+16]) & (np.r_[B.starts[1:],np.inf]>nodes[first]))[0]
            rr=np.array([B.rows[k][:3] for k in xx]);vv=np.stack([B.data(k) for k in xx])
            np.savez(folder/f'border-{bi}.npz',rows=rr,coeff=vv,orders=np.arange(B.first,B.last))
        np.savez(folder/'installed-target.npz',first=first,nodes=nodes[first:first+17],principal=principal[idx],
                 old=old[idx],low=dl[idx],high=dh[idx])
    # Only four existing weak observations use the five promoted controls.
    np.savez(out/'pilot-refined-force.npz',cells=PILOT,low=dl[list(PILOT)],high=dh[list(PILOT)])
    print('R628_FIRST_VARIATION_PREP',len(blocks),np.count_nonzero(wanted),len(PILOT),flush=True)



def border_on(l, r, z, kappa, H, he):
    rows=z['rows']; k=np.searchsorted(rows[:,0],l,'right')-1
    L,R,rad=rows[k]
    if not L<=l<r<=R:raise ValueError('frozen column interval')
    vc=z['coeff'][k]; co,_=clock_power([Ball(x) for x in vc],0.,l,r,L,R)
    v=np.stack([x.c for x in co]);er=np.stack([np.broadcast_to(x.r,x.c.shape) for x in co])
    mu=H[:,:len(v)]@v
    me=(abs(H[:,:len(v)])@er+he[:,:len(v)]@(abs(v)+er)+ROUND*(abs(H[:,:len(v)])@abs(v)))*UP
    return mu*DT(kappa.c),((me*float(kappa.mag())+(abs(mu)+me)*float(kappa.r))*UP),float(kappa.mag())*rad*UP


def measure(root,out):
    if np.finfo(DT).eps>=2e-19:raise ValueError('extended precision required')
    out.mkdir(exist_ok=True,parents=True)
    files=json.loads((root/'windows.json').read_text())
    target=np.load(root/'installed-target.npz',allow_pickle=False);first=int(target['first'])
    n0=16; nodes=target['nodes'];principal=target['principal']
    if len(nodes)!=17:raise ValueError('original body range')
    full=np.zeros((n0,7,355,3),DT); fees=np.zeros_like(full)
    model=np.zeros((n0,3,3),DT);identity=np.zeros((n0,3,3,3),DT);frozen=np.zeros((n0,3,2),DT)
    ksets=[dict(np.load(root/f'border-{j}.npz',allow_pickle=False)) for j in range(2)]
    xc=json.loads((root/'true-amplitude-clock.json').read_text());xs=np.array([x['l'] for x in xc])
    raw=mappath(root/'reference.bin');n=2049
    def matrices(spec):
        return {key:np.stack([raw[o//8:o//8+n] for o in offsets]).astype(DT) for key,offsets in spec.items()}
    count=0;coverage=np.zeros(n0,DT);clockmax=np.zeros(2)
    for name in files:
        base=json.loads((root/name/'reference.json').read_text())
        t=json.loads((root/name/'physical-trial.json').read_text())
        if base['bytes']!=raw.nbytes or base['O']!=O or base['N']!=4096:raise ValueError('physical tape size')
        if count==0:
            geo=matrices(base['basis']);phy=matrices(base['physical'])
            ge=np.asarray(base['rad']);pe=np.asarray(base['pr'])
            nw=np.ones(n,DT)/2048;nw[[0,-1]]/=2
            project=[phy[key]*nw for key in ('C','S')]
        tr=t['trial'];starts=np.array([v[0] for v in tr]);legacy=np.array(t['originalClock'])
        for l,r,fields in base['pieces']:
            i=int(np.searchsorted(nodes,l,'right')-1)
            if not 0<=i<n0 or r>nodes[i+1] or first+i in PILOT:raise ValueError('incorrect restricted parent')
            L,R=nodes[i:i+2];ig=np.searchsorted(starts,l,'right')-1;gl,gr,input_co=tr[ig]
            cw=xc[np.searchsorted(xs,l,'right')-1]
            if not gl<=l<r<=gr or not cw['l']<=l<r<=cw['r']:raise ValueError('unaligned calibrated primitive')
            g,gp=[clock_series(cw[a],cw[b],l,r,cw['l'],cw['r']) for a,b in (('g','gR'),('gt','gtR'))]
            legacy_row=legacy[np.searchsorted(legacy[:,0],l,'right')-1]
            if not legacy_row[0]<=l<r<=legacy_row[1]:raise ValueError('original metric clock boundary')
            for new,values,er in ((g,legacy_row[7:10],legacy_row[10]),(gp,legacy_row[3:6],legacy_row[6])):
                old=clock_series([(y,y) for y in values],er,l,r,*legacy_row[:2])
                if abs(new.c[0]-old.c[0])>UP*(new.e+old.e+1e-16*(new.n+old.n))+1e-130:
                    raise ValueError(('actual amplitude calibration',l,r,float(new.c[0]),float(old.c[0])))
            am=lambda z:float(np.max(z.n+z.e)*UP)
            clockmax=np.maximum(clockmax,[am(g),am(gp)])
            f=[]
            for j,(offset,m,er,odd) in enumerate(fields):
                v=raw[offset//8:offset//8+(O+1)*(m+1)].reshape(O+1,m+1)
                if j==1:ws=float((np.sum(abs(v))+er)*1.055**196*UP)
                f.append(sample(v,er,geo['S' if odd else 'C'][:m+1],ge[odd,:m+1]) if m else Series(v[:,0],er))
            F,W,X,C,M,p,a,wi,u,k=f
            inv=W.inverse(root=True);J=inv*inv*inv;w2=wi.inverse();K=k*wi
            N=F*w2*J;v2=W+wi*(p*p+a*a);vf=2*w2*K*J+3*N*W.inverse()
            vm=N*(Series.con(1)-3*v2*W.inverse())-2*w2*J*(X+C+K*v2)
            mt=-(gp*inv);mv=g*vm-gp*J*(p*C-a*M)
            sc=np.array([[am(C*J),am(M*J),0.],[am(M*J),am(X*J),0.],[0.,0.,am(vf)]])
            H,E=shape_integrals(l,r,L,R);dH,dE=derivative_integrals(l,r,L,R)
            for j,co in enumerate(input_co):
                def test(dr,da):
                    c,er=restrict(co,dr,l,r,gl,gr);mode=(-MODES[:47] if da else 1)
                    bound=float(np.sum((np.sum(abs(c),axis=0)+er)*abs(mode))*2.64*UP)
                    return sample(c*mode,er*abs(mode),phy['S' if da else 'C'][:47],pe[:47]),bound
                (v,vb),(dt,tb),(da,ab)=[test(d,s) for d,s in ((0,0),(1,0),(0,1))]
                eta=Ball(*t['eta'][j]);et=Series.con(DT(eta.c),DT(eta.r))
                slots=(J*(M*da-C*dt)+et*mt,J*(M*dt-X*da),N-vf*v+et*mv)
                ww=am(w2);wm=np.sqrt(ww)*UP;kk=am(K);nm=8e-8*ww*2.09
                vl=ws+1.529**2+.707**2
                e=float(eta.mag());gb=am(g);gtb=am(gp)
                strip=[2.09*(12.251*tb+1.475*ab)+e*gtb/.613**.5,
                       2.09*(1.475*tb+8.206*ab),
                       nm*(1+3*vb/.613+e*gb*(1+3*vl/.613))+
                       2*ww*2.09*(kk*vb+e*gb*(8.206+12.251+kk*vl))+
                       e*gtb*2.09*wm*(1.529*12.251+.707*1.475)]
                for slot,field in enumerate(slots):
                    H0,Herr=(dH,dE) if slot==0 else (H,E)
                    c=field.c@project[int(slot==1)].T
                    dft=(DT(4*n+12)*np.finfo(DT).eps+max(pe))*np.sum(abs(field.c)*nw)*UP
                    cf=(np.sqrt(np.sum(field.e**2*nw)*UP)+np.sqrt(709)*(dft+2.0001e-34*strip[slot]))*UP
                    model[i,slot,j]+=(r-l)*cf*cf*UP
                    mult=-MODES if slot==1 else 1
                    add=(H0@c)*mult
                    fees[i,:,:,j]+=(Herr@abs(c)+ROUND*(abs(H0)@abs(c)))*abs(mult)+ROUND*(abs(add)+abs(full[i,:,:,j]))
                    full[i,:,:,j]+=add
                for layer in range(3):
                    ferror=sc@np.asarray(t['guards'][ig][layer][j])
                    identity[i,layer,:,j]+=(r-l)*ferror**2*UP
                kap=Ball(*t['kappa'][j])
                for z in ksets:
                    order=z['orders'];points=slice(int(order[0]),int(order[-1])+1)
                    val,er,mc=border_on(l,r,z,kap,H,E)
                    fees[i,:,points,j]+=er+ROUND*(abs(full[i,:,points,j])+abs(val));full[i,:,points,j]+=val
                    for nwt,rho in enumerate(RHO):
                        _,wa,wv=(principal[i]/34+rho)*(1-3e-12)
                        frozen[i,j,nwt]+=(r-l)*mc**2/(wv+(3*order[0])**2*wa)*UP
            count+=1;coverage[i]+=r-l
    mask=np.ones(n0,bool)
    for cell in PILOT:
        if first<=cell<first+n0:mask[cell-first]=False
    if not np.allclose(coverage,np.where(mask,np.diff(nodes),0),rtol=1e-12,atol=1e-23):
        raise ValueError('incomplete seven-interval coverage')
    # The five original Cartan columns are the same on both sides. Subtract
    # only the three first-order unrefined controls and both signed corrections.
    u=(1-Ball(1.699864e-7,1e-22)/Ball(2.171e-7))/2
    a=target['old'];lo,hi=target['low'],target['high'];force=np.zeros(a.shape[:-1]);force[:,:,:25]=lo;force[:,:,47:]=hi
    shifts=np.zeros_like(full,dtype='float64');radius=np.zeros_like(shifts)
    for j,(p,q) in enumerate(((u,u),(u,1-u),(1-u,1-u))):
        o=Ball(a[...,0])*(1-p)*(1-q)+Ball(a[...,1])*(p*(1-q)+q*(1-p))+Ball(a[...,2])*p*q
        center=full[...,j].astype('float64')
        ee=(fees[...,j]+abs(full[...,j]-center))*UP
        z=Ball(center,np.asarray(ee,float)*UP)-o-Ball(force)
        shifts[...,j]=z.c;radius[...,j]=np.broadcast_to(z.r,z.c.shape)*UP
    shifts[~mask]=0;radius[~mask]=0
    def padded(x):return np.asarray(x*UP,float)*UP
    np.savez_compressed(out/'meridian-first-variation.npz',first=first,nodes=nodes,mask=mask,
        increment=shifts,incrementRadius=radius,firstWeakModel2=padded(model),stencil2=padded(identity),
        frozen2=padded(frozen),trueClockMaximum=clockmax,originalRank=32)
    print('PHYSICAL_MERIDIAN_WINDOW',first,count,mask.sum(),clockmax.tolist(),
        np.sqrt(model.sum(axis=0)).max(),flush=True)


def join(root,out):
    from material_terminal_joint_source import shape_dual
    from r607_join_weak_quadratic import MANIFEST
    from r628_joint_first_weak_variation import restrict_quadratic
    out.mkdir(exist_ok=True,parents=True)
    rank=unique(root/'mask','retained-cell-squares.npz');ledger=json.loads(unique(root/'mask','retained-cell-squares.json').read_text())
    if digest(rank)!=ledger['arraySHA256']:raise ValueError('target ledger')
    with np.load(rank) as r:
        nodes=r['nodes'];pr=r['principal'];bb=np.sort(r['blockStarts'][:32]);qq=r['originalQ2'];high=r['high2']
    ids=np.concatenate([np.arange(i,i+16) for i in bb])
    shape=(len(ids),7,355,5);inc=np.zeros(shape);rad=np.zeros(shape)
    model=np.zeros((len(ids),3,3));frame=np.zeros((len(ids),3,3,3));kap=np.zeros((len(ids),3,2))
    seen=np.zeros(len(ids),int);i0={int(i):k for k,i in enumerate(ids)};shas=[]
    elev=lambda a:[a[0],(a[0]+a[1])/2,(a[0]+4*a[1]+a[2])/6,(a[1]+a[2])/2,a[2]]
    packets=list((root/'pieces').rglob('meridian-first-variation.npz'))
    if len(packets)!=32:raise ValueError('need all 32 new observations')
    for f in packets:
        shas.append(digest(f))
        with np.load(f) as t:
            start=int(t['first']);mask=t['mask'];cells=start+np.flatnonzero(mask);at=[i0[i] for i in cells]
            if start not in bb or not np.array_equal(t['nodes'],nodes[start:start+17]):raise ValueError('wrong signed block')
            promoted=elev([Ball(t['increment'][...,i],t['incrementRadius'][...,i]) for i in range(3)])
            for i,z in enumerate(promoted):
                inc[at,:,:,i]=z.c[mask];rad[at,:,:,i]=np.broadcast_to(z.r,z.c.shape)[mask]
            model[at]=t['firstWeakModel2'][mask];frame[at]=t['stencil2'][mask];kap[at]=t['frozen2'][mask];seen[at]+=1
    with np.load(unique(root/'archive','pilot-refined-force.npz')) as stored:
        if not np.array_equal(stored['cells'],PILOT):raise ValueError('four original rows')
        force=np.zeros((4,7,355));force[:,:,:25]=stored['low'];force[:,:,47:]=stored['high']
    for side,part,offset in [('south',4,0),('north',26,2)]:
        obs=root/'pilot'/side
        p=unique(obs,'joint-weak-meridian.npz');shas.append(digest(p))
        with np.load(p) as t, np.load(unique(root/'stencils',side+'-quintic-identities.npz')) as st:
            cells=np.asarray(PILOT[offset:offset+2]);at=np.array([i0[i] for i in cells]);seen[at]+=1
            if not np.array_equal(t['cells'],cells) or not np.array_equal(st['nodes'],nodes[cells[0]:cells[-1]+2]):raise ValueError('incorrect four pilot IDs')
            qroot=root/('quarter-'+str(part));qd=unique(qroot,'summary.json').parent
            bh,zh=MANIFEST[part]
            rep=json.loads((qd/'summary.json').read_text())
            if digest(qd/'body.npy')!=bh or digest(qd/'bounds.npz')!=zh or digest(qd/'rounding.npy')!=rep['files']['rounding.npy']:raise ValueError('incorrect genuine quadratic')
            pos=cells-4119*part//32
            q=np.load(qd/'body.npy',mmap_mode='r')[pos];qr=np.load(qd/'rounding.npy',mmap_mode='r')[pos]
            q5=restrict_quadratic([Ball(q[...,i],qr[...,i]) for i in range(5)])
            # The same literal quadratic center is present in both source representations.
            for i in range(5):
                cen=t['source-minus-three-%d'%i]
                err=np.minimum(t['source-minus-three-radius-%d'%i],st['pureArithmetic'])
                z=Ball(cen,err)-q5[i]-force[offset:offset+2]
                inc[at,:,:,i]=z.c;rad[at,:,:,i]=np.broadcast_to(z.r,z.c.shape)
            model[at]=t['modelSquared'];ratio=st['ratio']
            for layer in range(3):
                frame[at,layer]=t['frameSquared']*(ratio[layer][None,None,:]**2)*UP
            kap[at]=t['frozenFrame'][:,None,None]**2/np.array(RHO)[None,None,:]*UP
    if np.any(seen!=1):raise ValueError('source pieces must be covered exactly once')
    np.savez_compressed(out/'signed-seven-window-increment.npz',cells=ids,nodes=nodes,reserve=RHO,
            center=inc,radius=rad,model2=model,stencil2=frame,frozen2=kap)
    nominal=[];common=[];updated=[]
    rr=np.zeros((4119,7,355));cc=np.zeros_like(rr);outside=ledger['trials']['32']['outside']
    om=np.ones(4119,bool);om[ids]=False
    for k,rho in enumerate(RHO):
        W=(pr/34+rho)*(1-3e-12);wc=W[ids]
        # The coupled old model is priced on the complement alone. The old
        # harmonic endpoint force estimate may use the whole test norm.
        od=(high[om,k].sum()+np.sum(qq[om]/(MASS[:47]*(W[om,2,None]+W[om,1,None]*MODES[:47]**2))))*UP
        outforce=float(outside[k]['force'])
        mo=elev([Ball(x) for x in outside[k]['modelControls']])
        center=[]
        for j in range(5):
            cc[ids]=inc[...,j];rr[ids]=rad[...,j]
            center.append(shape_dual(cc,rr,np.diff(nodes),W))
        nominal.append(center);c=[];u=[]
        for layer in range(3):
            e=np.sqrt(model)*UP+np.sqrt(frame[:,layer])*UP
            en=elev([Ball(e[:,:,i]) for i in range(3)])
            # Combine frozen-column radii only after taking their per-cell root.
            km=elev([Ball(np.sqrt(kap[:,i,k])*UP) for i in range(3)])
            cs=[];us=[]
            for j in range(5):
                h=np.sqrt(np.sum(en[j].mag()**2/wc,axis=1)*UP)+km[j].mag()
                ni=np.sqrt(np.sum(h*h)*UP)*UP;old=float(mo[j].mag())*UP
                fee=min(outforce+np.hypot(old,ni),np.hypot(np.sqrt(od)*UP+old,ni))*UP
                cs.append(float(ni));us.append(float(fee+center[j])*UP)
            c.append(cs);u.append(us)
        common.append(c);updated.append(u)
    report=dict(cells=ids.tolist(),rankSHA256=digest(rank),chunkSHA256=sorted(shas),nominal=nominal,inside=common,
        outside=outside,updated=updated,centerSHA256=digest(out/'signed-seven-window-increment.npz'),
        scope='replaces only the existing retained force and combined physical field/parameter model; remaining caps, first-order transfers, true Q, continuous radial complement, scalar borders and phase remain separately charged')
    (out/'seven-window-total.json').write_text(json.dumps(report)+'\n')
    print('R628_SEVEN_WINDOWS',report['centerSHA256'],json.dumps(dict(nominal=nominal,inside=np.max(common,axis=2).tolist(),updated=np.max(updated,axis=2).tolist())),flush=True)


if __name__=='__main__':
    if sys.argv[1]=='prepare':prepare(Path(sys.argv[2]),Path(sys.argv[3]))
    elif sys.argv[1]=='measure':measure(Path(sys.argv[2]),Path(sys.argv[3]))
    elif sys.argv[1]=='join':join(Path(sys.argv[2]),Path(sys.argv[3]))
    else:raise ValueError('unknown meridian calculation')
