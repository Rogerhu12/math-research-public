"""Signed residuals of the explicit physical family on the two complete sextic waves."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from material_terminal_explicit_trial import geometry,add,mul,prod,function
from r596_signed_quadratic_wave_loads import FEE, H, TRACE, elevate

UP=1.0000001
X=1.699863e-7

def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def verified(root,name,sha):
    for path in root.rglob(name):
        if digest(path)==sha:return path
    raise ValueError(('missing verified input',name))

def extended_low(nodes,root):
    path=verified(root,'explicit-control-jet-rows.npz','a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd')
    with np.load(path) as f:
        grid=f['grid'];a=f['upper'][:,0,:,1]
        if not np.array_equal(f['orders'],[[0,0],[1,0],[0,1],[0,2],[1,1],[0,3],[1,2],[2,0]]):
            raise ValueError('physical derivative order')
        if grid[0]!=nodes[0] or grid[-1]!=nodes[-1]:raise ValueError('different domain')
        out=[]
        for l,r in zip(nodes[:-1],nodes[1:]):
            first=np.searchsorted(grid,l,'right')-1;end=np.searchsorted(grid,r,'left')
            out.append(np.max(a[first:end],axis=0))
    return np.array(out).T

def physical_jet_inputs(root,notes):
    energy=verified(root,'energies.bin','68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868')
    raw=energy.read_bytes()
    if raw[:8]!=b'MEREN001':raise ValueError('wave tape header')
    cost=np.frombuffer(raw,dtype='<f8',offset=8).reshape(4119,12)
    nodes=np.r_[cost[:,0],cost[-1,1]]
    if not np.all(nodes[1:]==cost[:,1]):raise ValueError('misaligned wave tape')
    lo,hi,W,outer,mat=geometry(nodes,json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text()))
    h=np.diff(nodes);rt=np.sqrt(h)*UP;iw=1/lo
    t=extended_low(nodes,root)
    sh=(nodes[1:]>6.2157)&(nodes[:-1]<6.23099)
    d=(7/2048)**2;dp=7/2048
    t0=np.stack([t[0],iw*t[1],iw*t[2],iw**2*(t[4]+1.003*t[2]),iw**2*(t[3]+1.003*t[1])])
    t0+=X*sh*np.stack([2.32*d+0*iw,2.32*dp*iw,.789*d*iw,.789*(dp+1.003*d)*iw**2,
                         (3.14*d+1.003*2.32*dp)*iw**2])
    report=next(root.rglob('short-collars.json'))
    record=json.loads(report.read_text())
    arrays={}
    for n in ('physical-jets','material-jets','component-norms','local-h1'):
        p=report.parent/(n+'.npy')
        if digest(p)!=record['files'][p.name]:raise ValueError(n)
        arrays[n]=np.load(p,mmap_mode='r')
    if np.max(arrays['physical-jets'][:,2,0,3])>=.0001:raise ValueError('different C2 fields')
    exact=arrays['physical-jets'][:,0,0,:].max(axis=-1).T
    r=arrays['material-jets'][:,0,0].max(axis=-1).T
    s0=np.minimum(exact[[0,1,2,4,5]],np.stack([r[0],iw*r[1],iw*r[2],
                            iw**2*(r[4]+1.003*r[2]),iw**2*(r[5]+1.003*r[1])]))*UP
    cs=arrays['component-norms']
    sc=cs[:,1,0].max(axis=-1).T
    s2=np.minimum(s0*rt,np.stack([sc[2],iw*sc[0],iw*sc[1],
                  iw**2*(1062*sc[0]+1.003*sc[1]),iw**2*(1062*sc[1]+1.003*sc[0])]))*UP
    def cartan(mt,ms):
        y=mt*t0+ms*s0;z=mt*t0*rt+ms*s2
        e=mt*8.448e-13+ms*8.18e-18
        G=UP*(1.235*e*(nodes[1:]>=4.647299)+mt*X*d*sh)
        U=UP*(24.2*e*((nodes[1:]>=4.647299)&(nodes[:-1]<=6.757001))+mt*X*dp*sh)
        y[3:]+=3e-9*iw*y[[2,1]];z[3:]+=3e-9*iw*z[[2,1]]
        y=y*UP+1e-139;z=z*UP+1e-139
        P=np.where(outer,.795,1.515);B=np.where(outer,.016,.516)
        def slope(b,i):
            return b,y[i]+G*b,z[i]+G*b*rt,G*z[i]+.5*G**2*b*rt
        def hess(b,i,f,j,o):
            a=y[i]+U*f*iw;c=z[i]+U*f*iw*rt
            return b,a+2*G*(b+o),c+2*G*(b+o)*rt,U*iw*z[j]+2*G*c+2*G**2*(b+o)*rt
        p=slope(P,1);a=slope(B,2)
        C=hess(np.where(outer,3.863,7.53),4,P,1,1);M=hess(np.where(outer,.074,1.145),3,B,2,0)
        w=(hi,hi*G,hi*G*rt,hi*G**2*rt/2);u=(1.003,U,U*rt,0.)
        R=(10.1,2*y[0],2*z[0],0.);T=add(R,mul(a,a));D=add(T,mul(p,p))
        b=np.sqrt(W)*(1-1e-10)
        isq=function(D,1/b,1/(2*b*W),3/(8*b*W**2));sq=function(D,3.2,1/(2*b),1/(8*b**3))
        inv=lambda x:function(x,1/W,1/W**2,1/W**3)
        it=inv(T);ir=inv(R)
        P=add(prod(w,p,C,it,isq),prod(u,sq,it))
        A=add(prod(w,p,M,it,isq),prod(w,a,sq,ir,it))
        V=add(prod(w,w,sq,ir,ir),prod(w,ir,add(mul(p,P),mul(a,A))))
        return np.stack([o[3] for o in (P,A,V)],axis=1)*UP+1e-135
    E=cost[:,2:8].reshape(4119,3,2)
    complete=cartan(1,1)
    mixed=np.min([cartan(v,v+1/v) for v in (1/16,1/8,1/4,1/2,1.,2.,4.)],axis=0)
    # R497 reference real cubic errors, evaluated against both actual fields.
    D,S,J,V=cost[:,8:].T
    p,a,z=np.moveaxis(cs[:,0,0],1,0)
    ref=np.stack([D[:,None]*p+S[:,None]*a,S[:,None]*p+J[:,None]*a,V[:,None]*z],axis=1)
    bank=np.einsum('kic,kit->ct',ref,E)*UP
    # Original polar cuts have zero smoothing height.
    d,s,g,v=mat.T
    lam=(d+g+np.hypot(d-g,2*s))*.5
    col=arrays['local-h1'][:,1,0,:]
    smooth=np.einsum('kc,kt->ct',col,np.hypot(lam[:,None]*np.hypot(E[:,0],E[:,1]),v[:,None]*h[:,None]/3*E[:,2]))*UP
    seam=.47*6.220e-17*np.sqrt(np.sum(E[[0,-1]]**2,axis=(0,1)))*UP
    return nodes,E,np.einsum('ki,kit->t',complete,E)*UP,np.einsum('ki,kit->t',mixed,E)*UP,bank,smooth,seam

def retained_waves(root,nodes,E,notes):
    """Test all uncondensed endpoint covectors; pay the remaining five bubbles."""
    trace=verified(root,'values.npy','7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad')
    wave=np.load(trace,mmap_mode='r')[:,:,[1,3]]
    costs=verified(root,'new.ndjson','e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848')
    cover=np.array([json.loads(line) for line in costs.read_text().splitlines()])
    if cover.shape!=(582,8):raise ValueError('changed original material cover')
    folders=[]
    for p in root.rglob('summary.json'):
        if p.with_name('reference-radii.npy').exists():
            record=json.loads(p.read_text());folders.append((record['first'],p.parent,record))
    if len(folders)!=8:raise ValueError('incomplete reference residual data')
    pos=0
    center=np.zeros((3,2));rad=center.copy();bubble=center.copy()
    j=np.arange(355)
    angular=np.where(j,.5,1.)*np.sqrt(1.+9*j*j)
    cut=np.sqrt(np.einsum('i,eik->ek',angular,wave[[0,-1]]**2))*UP
    weight=np.zeros(2);eta=np.zeros(2)
    for start,folder,rec in sorted(folders):
        stop=rec['end']
        if start!=pos:raise ValueError('incomplete material trial')
        def take(name,key):
            path=folder/(name+'.npy')
            if digest(path)!=rec[key]:raise ValueError(name)
            return np.load(path,mmap_mode='r')
        rho=take('reference-radii','referenceRadiusSHA')[:,:4]
        endpoint=take('endpoint-residuals','endpointResidualSHA')
        radius=take('endpoint-radius','endpointRadiusSHA')
        square=take('retained-bubble-squares','retainedBubbleSHA')
        c=wave[start:stop+1]
        center+=np.einsum('ijv,ijq->vq',endpoint,c,optimize=True)
        rad+=np.einsum('ijv,ijq->vq',radius+2e-10*abs(endpoint),abs(c),optimize=True)
        # sum |r_b| |q_tau| locally, using the five exact derivative Gram weights.
        if square.shape!=(stop-start,3) or not np.all(square>=0):
            raise ValueError(('invalid bubble weight',square.shape))
        bubble+=np.sqrt(square).T@E[start:stop,0,:]
        for i in range(start,stop):
            rows=cover[(cover[:,0]<nodes[i+1])&(cover[:,1]>nodes[i])]
            change=rows[:,2:].max(axis=0)
            d,s,g,v=(rho[i-start]+change[:4])*(1+1e-10)+1e-143
            k=np.sqrt(d/g)
            W=(.05*np.array([d+s*k,g+s/k,v])*(1+1e-11)+[1e-10,1e-10,1e-9])*UP
            weight+=(W[:,None]*E[i]**2).sum(axis=0)
            # True R596 to true R497 material eta, for the scaled column.
            eta+=np.sqrt(nodes[i+1]-nodes[i])*(change[4]*E[i,0]+change[5]*E[i,2])
        pos=stop
    if pos!=4119:raise ValueError('incomplete clock')
    w=np.sqrt(weight)*UP
    expected=np.sqrt(.002062864)*1.308e-16+np.sqrt(1.463023e-7)*8.483e-19
    # The R596 comparison uses the true reference physical normalization,
    # its separate north scale, and the fixed original exterior column.
    # In sources() the two physical-geometry radii occur as explicit positive
    # addends to the original bank/clock radii. The same weighted certificate
    # therefore encloses the reference-only regular columns.
    fee=(w*expected+(2*8.00002e-6*cut[1]+(2*1.6e-7+200*5.024e-11)*H)*1.308e-16)*UP
    arithmetic=3e-11*(1.34601e-13+1.308e-16+8.483e-19)*H
    return center,(rad+bubble+arithmetic)*UP,fee,w,eta,cut

def assemble(root,notes):
    nodes,E,fullQ,mixedQ,bank,smooth,seam=physical_jet_inputs(root,notes)
    Hn=np.array([8.038838,7.835373])
    vn=np.sqrt(np.sum(E[:,2]**2,axis=0))*UP
    full=next(root.rglob('full-wave-source.json'))
    j=json.loads(full.read_text())
    if j['bodySha']!='05520c5b2c243068c3cc45f9b282dc57a4c8fc51404131948496b47de00ad103':
        raise ValueError('changed signed five-coefficient action')
    report=json.loads(next(root.rglob('joined-physical-load.json')).read_text())
    weights=np.asarray(report['weights'])
    if weights.shape!=(5,3) or not np.array_equal(weights[1],[-2.171e-7,0,2.171e-7]):
        raise ValueError('different physical control')
    center=j['signed']
    # The unshifted P6 solve used exactly the base loads and both cut rows.
    ref=np.asarray(center['lower'])+np.asarray(center['higher'])+weights[1,:,None]*np.asarray(center['compact'])
    bend=elevate(ref);q5=np.array(center['quadratic'])
    ar=np.array(j['arithmetic'])*UP
    fee=FEE@abs(weights)+np.sum(np.asarray(report['retainedPhysicalParameterFees'])[:2],axis=0)+np.asarray(report['assembly'])
    fee+=1.148e-21+abs(weights[1])*(1.518e-13+1.275e-20)+np.array([2.791e-19,0.,2.791e-19])
    linear=fee[:,None]*Hn+np.asarray(report['capFee'])[:,None]*TRACE+np.array(j['sourceModel'])[None,:]
    # The exact directional shooting convention on the five known trials.
    linear+=1.699061e-20*vn+(1.1821e-10*2.056e-11+1e-27)*Hn
    # The original matched low and trace variables carry the fixed exterior column.
    # Removing it here costs at most 4.329382 times the ordinary L2 test norm.
    frozen=4.329382*7.223e-20*vn
    # Enclose the defect of the unshifted encoded action with all original free cuts.
    official=next(root.rglob('matched-source-field-change.json'))
    rr=json.loads(official.read_text())
    rN=np.asarray(rr['referenceRetainedResidual'])
    if rN.shape!=(3,) or max(rN)>8.007e-22:raise ValueError(('unshifted retained residual',rN))
    encoded=rN[:,None]*Hn
    # Separate bank-to-raw parameter model, caps and residual scalar potential.
    # The raw source and both true cap laws are expanded at the original R497 field.
    caps=np.asarray(rr['capHalfNorm'])
    if caps.shape!=(2,3):raise ValueError('changed reference trace')
    trace=((.000090+.000036)*caps[0,:,None]*testCut[0]+(.000017+.0000041)*caps[1,:,None]*testCut[1])*UP
    trace+=1e-22*Hn
    rc,rrad,parameter,w_norm,eta,testCut=retained_waves(root,nodes,E,notes)
    # These rows evaluate B_ref s - g. The actual signed load uses g - B_ref s.
    er0=np.maximum(-encoded,-rc-rrad);er1=np.minimum(encoded,-rc+rrad)
    if np.any(er0>er1):raise ValueError('uncondensed and whole-dual bounds are inconsistent')
    pot=3*(1.726**2)*1.885e-9/(.567**2.5)*1.34601e-13*vn
    fees=linear+bank+smooth+seam+frozen+trace+parameter+pot
    # The complete positive Cartan bound is independent of the separate signed
    # low Fourier quadratic. Keep both enclosures of the very same output.
    ee=elevate(fees)+ar
    lo0=bend+elevate(er0)-ee-fullQ;hi0=bend+elevate(er1)+ee+fullQ
    # The archived total includes both signed quadratic assembly roundoff and all
    # nonlinear cut charges. It bounds their positive sum for each vertex.
    qfee=np.array(j['entireKnownUpper'])*UP+mixedQ
    extra=elevate(fees-linear)+ar
    lo1=bend+q5+elevate(er0)-extra-qfee;hi1=bend+q5+elevate(er1)+extra+qfee
    rounding=2e-8*(abs(bend)+abs(q5)+ee+qfee+fullQ)+1e-131
    # Both estimates concern the output at the same control. Intersect bounds
    # after taking a Bernstein hull over each subinterval.
    def split(values,x):
        left=[];right=[];z=values
        while len(z)>1:
            left.append(z[0]);right.append(z[-1])
            z=(1-x)*z[:-1]+x*z[1:]
        return np.stack([*left,z[0]]),np.stack([z[0],*reversed(right)])
    def restriction(values,a,b):
        prefix,_=split(values,b)
        return split(prefix,a/b)[1]
    lower=np.array([np.inf,np.inf]);upper=-lower
    margin=(1-X/2.171e-7)*.5
    edges=np.linspace(margin-1e-12,1-margin+1e-12,33)
    for a,b in zip(edges,edges[1:]):
        lo=np.maximum(restriction(lo0-rounding,a,b).min(axis=0),restriction(lo1-rounding,a,b).min(axis=0))
        hi=np.minimum(restriction(hi0+rounding,a,b).max(axis=0),restriction(hi1+rounding,a,b).max(axis=0))
        if np.any(lo>hi):raise ArithmeticError('directional residual enclosures are disjoint')
        lower=np.minimum(lower,lo);upper=np.maximum(upper,hi)
    print('EXPLICIT_MATCHED_WAVE_LOADS',json.dumps(dict(
        physicalInterval=np.column_stack((lower,upper)).tolist(),normalizedUpper=(np.maximum(-lower,upper)/[8.03818554,7.82275949]*UP).tolist(),
        linearDelta=ref.tolist(),fiveQ=q5.tolist(),encodedCenter=rc.tolist(),encodedRadius=rrad.tolist(),weightedTest=w_norm.tolist(),etaChange=eta.tolist(),
        model=linear.tolist(),bank=bank.tolist(),smoothing=smooth.tolist(),polarRestoration=seam.tolist(),testTrace=testCut.tolist(),
        fullNonlinear=fullQ.tolist(),mixedNonlinear=mixedQ.tolist(),parameter=parameter.tolist(),potential=pot.tolist())))
if __name__=='__main__':assemble(Path(sys.argv[1]),Path(sys.argv[2]))
