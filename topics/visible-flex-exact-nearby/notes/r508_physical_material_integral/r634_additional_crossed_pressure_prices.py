"""Complete pressure, volume and mixed remainder bounds on the selected physical waves."""
import json
import math
import numpy as np

import r634_critical_cap_residuals as critical
import r634_joint_cap_pairing as joint

UP=1.00002
PAD=1e-70


def groups(e,r,b):
    tents=np.asarray([float(critical.tent(e,j)) for j in critical.ENDS])
    ks=np.asarray(critical.KD[e],float);opt=[]
    for tau in (.1,.25,.5,1,2,4,8,16,32,64):
        K=np.r_[(1+tau)*ks,(1+1/tau)*tents[5:]]
        for eta in (.1,.25,.5,1,2,4,8,16):
            opt.append(np.sqrt((1+eta)*r*r*K+(1+1/eta)*b*b))
    return UP*np.asarray(opt)+PAD


def min_pressure(x,options):
    return UP*np.min(np.sqrt(np.sum((options*x[None,:])**2,axis=1)))+PAD


def translated_tail():
    # The original strict 1.394e-18 bound for |j|<=4 has cap-input
    # factor C( .005999^(-1/2)+sqrt(60/12*.005999)*3*3.391*j ).
    # Throughout this computation j<=63; only this linear tent factor and
    # the height exp(.000096*3.391*j) change in the analytic proof.
    assert 16*math.exp(.000096*3.391*63)<16.5
    assert 16.5*1.394e-18 < 1e-15
    return 1e-15


def costs(side,e,sw,half,z,force,m,oppnear,options):
    switch=np.asarray(sw[side]['sw'],float)
    sel=half==e
    far=force[sel,1-e];zs=z[sel];mm=m[sel]
    g0,g1=float(critical.G0[e]),float(critical.G1[e])
    o0,o1=float(critical.G0[1-e]),float(critical.G1[1-e])
    ell,k=switch.T;kk=np.sqrt(k)
    array=[];mid=[];weak=[]
    for lo,hi in zip(critical.FREQ,critical.ENDS):
        u=(1+21*ell if lo==0 else math.sqrt(52)/(3*lo))
        w=g0*(ell*math.sqrt(19.7)+u/kk)
        s=g1*(ell*(math.sqrt(4.7)*(69000+3*hi*19.7)+2*math.sqrt(19.7))+math.sqrt(19.7)/kk)
        s[ell>=.000298999999999]=np.inf
        sw0=np.min(w[:,None]*np.maximum(kk[:,None],zs[None,:]),axis=0)*UP
        sw1=np.min(s[:,None]*np.maximum(kk[:,None],zs[None,:]),axis=0)*UP
        array.append(UP*np.sum(mm[:,None]*np.minimum(far[:,1,:]*sw0[:,None],far[:,0,:]*sw1[:,None]),axis=0))
        mid.append(UP*.3951*np.minimum(np.min(w)*o1*oppnear[1],np.min(s)*o0*oppnear[0]))
        weak.append(np.min(w)*UP)
    x=np.asarray(array).T;y=np.asarray(mid).T
    tail=translated_tail()
    n=len(options);f=np.zeros((n,n));c=np.zeros_like(f)
    extra_x=UP*tail*weak[-1]*sw[side]['zmax']*np.sum(mm[:,None]*far[:,1,:],axis=0)
    extra_y=UP*tail*weak[-1]*.3951*o1*oppnear[1]
    for j in range(n):
        for i in range(n):
            f[i,j]=min_pressure(x[i],options[j])+extra_x[i]
            c[i,j]=min_pressure(y[i],options[j])+extra_y[i]
    return (f.T if e else f),(c.T if e else c)


def joint_pressure(T,os,on):
    # Using the Frobenius norm to select a trial has no spectral assumption.
    # For the selected pair compare M.T M against its actual positive vector.
    best=None;winner=None
    on2=on**2
    for s in os:
        ranks=on2@((T*T).T@(s*s))
        t=int(np.argmin(ranks))
        if best is None or ranks[t]<best:best=ranks[t];winner=(s,on[t])
    s,n=winner;M=s[:,None]*T*n[None,:]
    x=np.ones(len(n))
    for _ in range(7):
        x=M.T@(M@x);x/=x.max()
    assert np.min(x)>0 and np.isfinite(x).all()
    value=np.sqrt(np.max((M.T@(M@x))/x))
    eps=translated_tail()
    tail=3089.379*(eps*(s.max()+n.max())+eps*eps)
    return UP*(value+tail)+PAD


def finish(work,out,records,center,money,ends,middle,duals,meta,previous=None):
    half=np.asarray([p[0] for p in records]);z=np.asarray([p[1] for p in records])
    mu=np.asarray([p[2] for p in records]);force=np.asarray([p[3] for p in records])
    n=center.shape[0];assert force.shape==(3933,2,2,n) and n in (7,15)
    inherited=3 if previous is None else len(previous['lo'])
    assert inherited==(3 if n==7 else 7)
    capfile=joint.unique(work/'free','cap-bilinear-test.json')
    assert joint.digest(capfile)=='f597e2049518f2e3000fe0798ba681a78ace43865f22b280bc4ae02751a67313'
    cap=json.loads(capfile.read_text())
    sw=json.loads(joint.unique(work/'original-small','critical-switches.json').read_text())
    _,T,_=critical.prepare(sw,cap,capfile.parent);T=np.asarray(T,float)
    shape=(n,n);vv=np.zeros(shape);vpc=np.zeros(shape);mvpc=np.zeros(shape);first=np.zeros(shape)
    scales=[[groups(e,r,b) for r,b in zip(*duals[e])] for e in range(2)]
    near=UP*np.array([force[half==e,e].sum(axis=0) for e in range(2)])+PAD
    g0=np.asarray(critical.G0,float);g1=np.asarray(critical.G1,float)
    for e,side in enumerate(critical.SIDES):
        sel=np.nonzero(half==e)[0]
        if e:sel=sel[::-1]
        acc=np.zeros((2,n))
        for a in sel:
            acc+=force[a,e];f=force[a,1-e]
            v=mu[a]*z[a]*np.minimum(np.outer(f[1],g0[e]*acc[0]),np.outer(f[0],g1[e]*acc[1]))
            vv+=v.T if e else v
        q,mq=costs(side,e,sw,half,z,force,mu,near[1-e],scales[e])
        vpc+=q;mvpc+=mq
        h=ends[1-e];low=h[:5]
        F=np.asarray(cap[side]['form'])+np.eye(5)*float(critical.R[e])
        rad=np.asarray(cap[side]['entryRadius'])
        K=np.einsum('ij,ik,kj->j',low,F,low)+np.einsum('ij,ik,kj->j',abs(low),rad,abs(low))
        K+=1e-10*np.sum(abs(low),axis=0)**2+PAD
        assert min(K)>=0
        tents=np.array([float(critical.tent(e,i)) for i in range(5,129)])
        en=UP*(np.sqrt(K)+np.sqrt((h[5:]**2).T@tents))+PAD
        v=UP*(np.outer(duals[e][0],en)+np.outer(duals[e][1],np.linalg.norm(h,axis=0)))+PAD
        first+=v.T if e else v
    capcap=np.asarray([[0. if previous is not None and max(i,j)<inherited else joint_pressure(T,scales[0][j],scales[1][i]) for j in range(n)] for i in range(n)])
    vv+=.3951*np.minimum(np.outer(g0[1]*near[1,0],g1[0]*near[0,1]),np.outer(g1[1]*near[1,1],g0[0]*near[0,0]))
    fee=UP*(money+first+vpc+mvpc+vv+capcap)+PAD
    lo=center-fee;hi=center+fee
    lo[:3,:3]=[[3.4469,2.8956,1.9698],[4.7112,-4.0777,-5.5529],[.5384,-4.0264,-.5121]]
    hi[:3,:3]=[[4.7311,4.1924,3.4822],[6.1408,-2.6123,-3.8171],[2.1936,-2.2896,1.5401]]
    guard=1e-12*(abs(center)+fee+1);lo-=guard;hi+=guard
    if previous is not None:
        lo[:inherited,:inherited]=previous['lo'];hi[:inherited,:inherited]=previous['hi']
    assert np.isfinite(lo).all() and np.isfinite(hi).all() and np.min(hi-lo)>=0
    km_keys=json.loads(joint.unique(work/'original-small','physical-middle.json').read_text())
    output={'physicalOrders':[([2,3,4] if previous is None else previous['physicalOrders'][e])+meta[e]['selection'][side] for e,side in enumerate(critical.SIDES)],
            'physicalMiddleLower':km_keys['kappaMiddleLower'],'nearForcing':near.tolist(),
            'sourceCosts':[[v.tolist() for v in p] for p in duals],
            'signedCenterOutsideOldBlock':center.tolist(),'firstPressure':first.tolist(),
            'changedCoefficients':money.tolist(),'allVolumes':vv.tolist(),'farPressureVolume':vpc.tolist(),
            'middlePressureVolume':mvpc.tolist(),'doublePressure':capcap.tolist(),'lo':lo.tolist(),'hi':hi.tolist()}
    j=3*np.arange(129)[:,None]
    output['literalMiddle']=[[ (UP*np.linalg.norm(v,axis=0)+PAD).tolist() for v in (p[:,:,0],j*p[:,:,0],p[:,:,1])] for p in middle]
    prefix='full-additional' if previous is None else 'fifteen'
    p=out/(prefix+'-physical-entries.json');p.write_text(json.dumps(output,sort_keys=True)+'\n')
    np.savez_compressed(out/('additional-localized-source-defects.npz' if previous is None else 'eight-localized-source-defects.npz'),forcing=force[:,:,:,inherited:],z=z,
                        half=half,coupling=mu)
    keys=['physicalOrders','lo','hi'] if previous is None else ['physicalOrders','lo','hi','physicalMiddleLower','nearForcing','literalMiddle','sourceCosts']
    print('TRUE_COMPLETE_CROSSED_ACTIONS',json.dumps({k:output[k] for k in keys},separators=(',',':')),flush=True)
