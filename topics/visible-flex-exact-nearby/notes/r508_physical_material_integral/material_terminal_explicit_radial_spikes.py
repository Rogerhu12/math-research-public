"""Bound the radial-Hessian parts on the actual nodal and polar collars."""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np

def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def find(root,name,sha):
    p=next(root.rglob(name))
    if digest(p)!=sha:raise ValueError('mixed physical artifact: '+name)
    return p

def positive_moments(coeff):
    # On every small interval a centered derivative bound encloses the polynomial.
    n=4096;d=1/n;x=(np.arange(n)+.5)*d
    p=np.polynomial.polynomial.polyval(x,coeff)
    slope=sum(i*abs(a) for i,a in enumerate(coeff))
    upper=(abs(p)+.5*d*slope+1e-12)*(1+1e-10)
    return np.array([upper.sum()*d,np.sum(upper*(x+.5*d))*d])*(1+1e-10)

def cut_moments(side):
    h=2**-16
    p=(1.728482e-14,1.185598e-14)[side];q=(5.393e-12,5.209e-12)[side]
    w=(.01831563,.00973327)[side]*(1-2*h-1e-9)
    z=p*positive_moments([0,-36,96,-60])+h*q*positive_moments([1,-9,18,-10])
    z+=1.003*(h*p*positive_moments([1,0,-18,32,-15])+h*h*q*positive_moments([0,1,-4.5,6,-2.5]))
    return z*np.array([1,h])/w**2*(1+1e-8)

def run(root,notes):
    z=np.load(find(root,'candidate-slot-comparison.npz','6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6'))
    physical=np.load(find(root,'physical-jets.npy','9e0e3e01fe52e5ea8d6403040815a6c68ce60bbd724a368ef6a397f56283c40d'),mmap_mode='r')
    shape=np.max(physical[:,0,0,:6],axis=-1)*(1+1e-10)
    mesh=z['nodes'];h=np.diff(mesh);area=z['integratedCollarHss'];body=z['rawTime']
    powers=np.load(find(root,'collar-powers.npy','0b99409f052ac6ab54c0344f6fec48a1f061822932fc3e9ea94489f7c1e3bef6'))
    fraction=np.sum(2.**(-powers.astype(float)),axis=1)*(1+1e-10)
    ed=np.zeros(len(h));erm=np.zeros_like(ed);eta=np.zeros_like(ed)
    extra=np.zeros((len(h),3));pairs=((0,0),(0,1),(1,1));n=3*np.arange(355);om=np.hypot(1,n)
    energy=None
    for p in (root/'features').rglob('*'):
        if not p.is_file():continue
        with p.open('rb') as f:
            if f.read(8)==b'MEREN001':
                if digest(p)!='68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868':raise ValueError('wrong complete tests')
                energy=np.fromfile(f,'<f8').reshape(4119,-1)
    if energy is None or not np.array_equal(energy[:,:2],np.column_stack([mesh[:-1],mesh[1:]])):raise ValueError('wrong physical wave mesh')
    ext=json.loads(next(root.rglob('extended-cuts.json')).read_text())['fields']
    data=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    groups=np.array(data['groups']);tab=np.asarray(data['upper'])
    for i,(l,r) in enumerate(zip(mesh[:-1],mesh[1:])):
        rows=tab[(groups[:-1]<r+2e-12)&(groups[1:]>l-2e-12)]
        j=.156;D=.156*3.86;S=.156*.071;G=.156*4.274;w=.208;iw=1/.00972;u=1.003;K=3.;cmin=.38;mc=.038;xc=1.12
        polar=l<groups[0]+2e-12 or r>groups[-1]-2e-12
        if len(rows):
            c=np.max(rows,axis=0)*(1+1e-9)+1e-13
            vals=np.array([c[11],c[12],c[13],c[14],c[7],c[8],c[9],c[15],c[2],c[1]+1e-7])
            if polar:vals=np.maximum(vals,[j,D,S,G,w,iw,u,K,mc,xc])
            j,D,S,G,w,iw,u,K,mc,xc=vals
        if l<6.230 and r>6.215:
            # The data include the independently measured support-56 enlargement.
            c=np.array([2.588,.09,.77,1.13,.34,.14,60,1.594,.636,.391,2.42,.815,.894,.146,.035,.0181])
            j,D,S,G,w,iw,u,K,mc,xc=np.maximum([j,D,S,G,w,iw,u,K,mc,xc],
                  [c[11],c[12],c[13],c[14],c[7],c[8],c[9],c[15],c[2],c[1]+1e-7])
        W=j**(-2/3);flat=l>=4.54 and r<=6.86;typed=l<7.11 and r>4.29
        J=1.001*j;CJ=1.002*(D+1e-4);wa=w*1.00001;wl=W*.999
        gh=0. if flat else J
        vh=3*wa**2*CJ/wl
        g=1.235 if r>=4.647299 else 0.
        cc=(2*g*(1+1/cmin)+13.261*wa*1.516/(.897*cmin)) if typed else 0.
        eh=wa**2*(2*g*J+CJ*(g*(1+6*2.216/wl)+cc))/16
        smooth=iw**2*(body[i,1]+u*body[i,0])*(1+1e-8)
        A=(area[i]+smooth*h[i]*fraction[i])*1.00001
        # Evaluation norm with free far endpoints: maximum coth(omega*h)/omega.
        ed[i]=np.max(A*(gh*n*n+vh)/(om*np.tanh(om*h[i])))*(1+1e-9)
        eta[i]=A*eh*(1+1e-9)
        # Linear signed q1/q3 variation: only the uncanceled field s and the polar lift.
        # The residual-potential remainder is covered in the inherited comparison.
        f=shape[i].copy()
        f[3]=smooth
        for side,active in enumerate((l<mesh[0]+2**-16,r>mesh[-1]-2**-16)):
            if active:
                lift=np.asarray(ext[side]['real'][:6])*(1+1e-8);lift[3]=0;f+=lift
        v,p,a,rr,ra,aa=f;dw=2*v+2*1.515*p+2*.516*a
        rel=1.5*dw/W;cg=mc*ra+xc*aa+K*dw/cmin
        angular=cg if flat else (max(rr,cg) if typed else rr)
        coeff=np.array([D*rel+j*aa,S*rel+j*ra,(G+j*1.885e-9/cmin)*rel+j*angular,2*w*w*K*j*rel])*(1+1e-7)+1e-100
        t,b,vv=energy[i,2:8].reshape(3,2)
        for k,(x,y) in enumerate(pairs):
            extra[i,k]=coeff@np.array([t[x]*t[y],t[x]*b[y]+t[y]*b[x],b[x]*b[y],vv[x]*vv[y]])*(1+1e-9)
    cut=[];room=(1.60e-6,.74e-6)
    for side in (0,1):
        moments=cut_moments(side)*1.00001
        # Here the full positive fields satisfy W>4.34, |C|<3.001.
        J=.111;wa=(.01834,.00975)[side];v=3*wa**2*3.001*J/4.34
        g=1.235 if side else 0.;e=wa**2*(2*g*J+3.001*J*g*(1+6*2.216/4.34))/16
        cap=moments[0]*(1062*J+v)
        lam=room[side]/cap*(1-2e-8)-1
        if lam<=0:raise ArithmeticError('insufficient full trace room')
        weak=moments[1]*(1062**2*J+v)*(1+1/lam)*(1+1e-9)
        ed[0 if not side else -1]+=weak
        eta[0 if not side else -1]+=e*moments[0]
        cut.append(dict(area=moments.tolist(),beta=lam,field=weak))
    # The norm of evaluation on the whole annulus into angular L2 is <1.00001.
    metric=1.00001*eta.sum()*(1+1e-9)
    full=float(ed.max()*(1+1e-9))
    print(json.dumps(dict(cut=cut,ordinaryField=full,maximumCell=int(ed.argmax()),
          scaledEta=metric,ordinaryJoint=full+metric,signedPair=extra.sum(axis=0).tolist(),
          jointRayleigh=.5*(full+math.hypot(full,2*metric)))),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
