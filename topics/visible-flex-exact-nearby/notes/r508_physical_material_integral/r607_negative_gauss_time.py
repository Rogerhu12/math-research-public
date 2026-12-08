"""Time-integrated physical Gauss residual on the explicit R607 negative band."""
import json,math,sys
from pathlib import Path
import numpy as np
from r607_explicit_two_wave_sources import digest,verified

UP=1.0000002
XR=np.array([0.,.0027,.0054])
XI=1.699863e-7
ETA=8.449e-13
TS,TN=4.671418214845624,6.230920331077979
SHIFT=2.2e-11

def one(root,name):
    hits=list(root.rglob(name))
    if len(hits)!=1:raise ValueError((name,len(hits)))
    return hits[0]

def original_polynomial(left,right,interiors,width,r):
    # Each mode is an exact Legendre P6 polynomial. For radial orders one
    # and two we differentiate its five integrated-Legendre bubble shapes.
    k=np.arange(2,7,dtype=float)[None,:,None,None]
    v=np.maximum(abs(left),abs(right))+np.sum(2*abs(interiors)/(2*k-1),axis=1)
    p=(abs(right-left)+(abs(right)+abs(left))*1e-14+2*np.sum(abs(interiors),axis=1))/width[:,None,None]
    pp=2*np.sum((k-1)*k*abs(interiors),axis=1)/width[:,None,None]**2
    n=3*np.arange(355);fac=np.cosh(n*r/3)*(1+2e-12)
    def norm(a,power):return np.max(np.einsum('ijb,j->ib',a,fac*n**power),axis=1)
    return np.stack([norm(v,0),norm(p,0),norm(v,1),norm(pp,0),norm(p,1),norm(v,2)],axis=1)*UP+1e-132

def base_angles(r):
    # At fixed time X_b, M_b and C_b have degrees 96,97,98 in y, since
    # d_theta=3 J(y)d_y for a degree-one J. W_b has degree at most 194.
    # W_b has positive real part on .07158 in physical X.
    b=3*r
    return (8.154*math.exp(96*b),1.145*math.exp(97*b),7.61*math.exp(98*b),
            min(4.427*math.exp(194*b),4.427*(.07158+r)/(.07158-r)),
            1.516*math.exp(96*b),.516*math.exp(97*b))

def difference(y,iw,u,k,g,gt,gtt_w2,r,shoulder):
    v,p,a,tt,ta,aa=y.T
    P,A=p*iw,a*iw
    X,M,C,W,baseP,baseA=base_angles(r)
    # Only the extra two-sided windows can extend past the original
    # negative band. The R603 physical root boxes enclose these windows.
    def edge(x,b):return np.where(shoulder,np.maximum(x,b),x)
    X=edge(X,17.);M=edge(M,7.);C=edge(C,8.);W=edge(W,5.)
    baseP=edge(baseP,12.);baseA=edge(baseA,2.3)
    g1=np.expm1(2*g)*(1+1e-12);ep=1+g1
    dx=g1*(X+1)+ep*((tt+u*p)*iw**2+gt*iw*(baseP+P))
    dm=g1*M+ep*((ta+u*a)*iw**2+gt*iw*(baseA+A))
    dc=g1*(C+1)+ep*((aa+u*p)*iw**2+gt*iw*(baseP+P))
    dw=2*v+g1*(baseP**2+baseA**2)+ep*(2*baseP*P+P**2+2*baseA*A+A**2)
    dk=g1*k+ep*gtt_w2
    return np.stack([C*dx,X*dc,2*M*dm+dm**2,dx*dc,k*dw,dk*(W+dw)],axis=1)*UP+1e-132

def measure(root,notes):
    low=verified(root,'explicit-control-jet-rows.npz','a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd')
    with np.load(low) as f:
        grid=f['grid'];T=f['upper'][:,:,:,1]
        if not np.array_equal(f['widths'],[0,.0009,.00225,.005]):raise ValueError('low complex widths')
    field=one(root,'short-collars.json')
    rec=json.loads(field.read_text())
    vals=verified(root,'values.npy',rec['referenceTrace'])
    v=np.load(vals,mmap_mode='r')
    npth=verified(root,'nodes.npy','83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff')
    nodes=np.load(npth);h=np.diff(nodes)
    mats=[]
    for key in ('material-jets','collar-powers'):
        p=field.parent/(key+'.npy')
        if digest(p)!=rec['files'][p.name]:raise ValueError(key)
        mats.append(np.load(p,mmap_mode='r'))
    narrow,powers=mats
    if narrow.shape!=(4119,3,2,6,3) or v.shape!=(4120,355,3):raise ValueError('P6 axes')
    old=np.zeros((4119,3,6));seen=np.zeros(4119,dtype=bool)
    for path in root.rglob('summary.json'):
        p=path.with_name('interiors.npy')
        if not p.exists():continue
        data=json.loads(path.read_text());l,u=data['first'],data['end']
        if data['nodalTraceSHA']!=rec['referenceTrace'] or digest(p)!=data['interiorSha256']:raise ValueError('response field')
        if np.any(seen[l:u]):raise ValueError('overlapping cells')
        seen[l:u]=True;s=np.load(p,mmap_mode='r')
        for a in range(l,u,64):
            b=min(a+64,u)
            for i,r in enumerate(XR):old[a:b,i]=original_polynomial(v[a:b],v[a+1:b+1],s[a-l:b-l],h[a:b],r)
    if not seen.all():raise ValueError('partial original meridian')
    desc=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    groups=np.array(desc['groups']);R=np.array(desc['upper'])
    intervals=[('negative',TS-SHIFT,TN+SHIFT)]
    for rad in (.00015,.0008,.006,.0625):
        intervals.extend([(f'south-{rad}',TS-SHIFT,TS+rad+SHIFT),(f'north-{rad}',TN-rad-SHIFT,TN+SHIFT)])
    intervals.extend([('south-both',TS-.00015+5e-14,TS+.00015-5e-14),('north-both',TN-.00015+5e-14,TN+.00015-5e-14)])
    sl=nodes[:-1]+h*np.exp2(-powers[:,0].astype(float))+2e-14
    sr=nodes[1:]-h*np.exp2(-powers[:,1].astype(float))-2e-14
    shell=[6.2157,6.2300] # includes the whole translated support to t0=1/1024
    metric=json.loads(one(root,'metric.json').read_text())
    ml=np.array([row['l'] for row in metric]);mr=np.array([row['r'] for row in metric])
    if len(ml)!=2952 or not np.array_equal(ml[1:],mr[:-1]):raise ValueError('different R497 metric clock')
    pts=np.unique(np.r_[nodes,grid,groups,ml,mr[-1:],sl,sr,shell,TS-1e-13,TN+1e-13,[v for _,a,b in intervals for v in (a,b)]])
    pts=pts[(pts>=intervals[-2][1])&(pts<=intervals[-1][2])]
    l,u=pts[:-1],pts[1:];d=(u-l)*UP+1e-148
    n=np.searchsorted(nodes,l,'right')-1;k=np.searchsorted(grid,l,'right')-1
    j=np.searchsorted(groups,l,'right')-1
    if np.any(u>nodes[n+1]) or np.any(u>grid[k+1]) or np.any(u>groups[j+1]):raise ValueError('noncovering row')
    corner=(l<sl[n])|(u>sr[n]);shoulder=(l<TS+1e-13)|(u>TN-1e-13)
    pulse=(l<shell[1])&(u>shell[0])
    iw=R[j,8]*UP;absu=R[j,9]*UP;absk=R[j,15]*UP
    width=7/2048;D=width**2;DP=width
    g=(1.2351*ETA+pulse*XI*D)*UP
    mk=np.searchsorted(ml,l,'right')-1
    valid=(mk>=0)&(u<=mr[-1]);idx=np.clip(mk,0,len(ml)-1)
    w0=np.array([r['w'][0] for r in metric])
    if np.any(w0<=0):raise ValueError('metric root')
    mag=lambda key:np.array([max(abs(r[key][0]),abs(r[key][1])) for r in metric])
    iw=np.minimum(iw,np.where(valid,UP/w0[idx],np.inf))
    absu=np.minimum(absu,np.where(valid,UP*mag('u')[idx],np.inf))
    absk=np.minimum(absk,np.where(valid,UP*mag('k')[idx]*iw**2,np.inf))
    gp=(np.minimum(24.2,np.where(valid,UP*mag('c')[idx],np.inf))*ETA+pulse*XI*DP)*UP
    gpp=(np.minimum(2501.,np.where(valid,UP*mag('dc')[idx]*iw**2,np.inf))*ETA+pulse*XI*iw**2)*UP
    coeff=notes/'2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json'
    cs=np.array(json.loads(coeff.read_text())['parts']['residual']['coefficientwiseWholeRadialBounds'],float)
    if len(cs)!=195:raise ValueError('different reference Gauss coefficients')
    full=[];parts=[]
    for i,r in enumerate(XR):
        y=r/3
        if i==0:
            low=T[k,0];mm=np.max(narrow[n,0,0],axis=-1)
        else:
            a,b=(0,1) if y<=.0009 else (1,2)
            mix=(y-(0.,.0009,.00225)[a])/((0.,.0009,.00225)[b]-(0.,.0009,.00225)[a])
            low=np.maximum(T[k,a],1e-145)**(1-mix)*np.maximum(T[k,b],1e-145)**mix
            mix=y/.00225;mm=np.maximum(narrow[n,0,0].max(axis=-1),1e-145)**(1-mix)*np.maximum(narrow[n,1,0].max(axis=-1),1e-145)**mix
        z=low[:,[0,1,2,7,4,3]]+np.where(corner[:,None],mm,old[n,i])
        AA=math.exp(9*y)*np.array([2.32*D,2.32*DP,.789*D,2.32,.789*DP,3.14*D])
        z=(z+XI*pulse[:,None]*AA)*UP+1e-130
        f=difference(z,iw,absu,absk,g,gp,gpp,r,shoulder)
        default=math.hypot(1.885e-9+sum(cs*2*np.sinh(1.5*r*np.arange(195))**2),sum(cs*np.sinh(3*r*np.arange(195))))*UP
        parts.append(f)
        local=f.sum(1)*UP;full.append(local)
        for label,start,end in intervals:
            m=(l>=start)&(u<=end)
            if abs(d[m].sum()-(end-start))>1e-5*(end-start):raise ValueError('incomplete target integral')
            refined=f[m].T@d[m]*UP
            print('R607_NEGATIVE_GAUSS',r,label,json.dumps(dict(difference=float(refined.sum()*UP),
                reference=float(d[m].sum()*default*UP),components=refined.tolist(),narrowTime=float(d[m&corner].sum()*UP),
                narrowDifference=float(d[m&corner]@local[m&corner]*UP),pointwise=float(local[m].max()*UP))))
    out=root/'negative-gauss-time-budgets.npz'
    np.savez_compressed(out,left=l,right=u,width_X=XR,upper=np.stack(full),terms=np.stack(parts),narrow=corner,physicalSupport=pulse)
    print('R607_GAUSS_TAPE',digest(out),len(l),flush=True)
if __name__=='__main__':measure(Path(sys.argv[1]),Path(sys.argv[2]))
