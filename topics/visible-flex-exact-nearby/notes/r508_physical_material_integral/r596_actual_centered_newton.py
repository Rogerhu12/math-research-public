"""Select a new meridional correction from the actual nonlinear density.

The input files already certify the reference source and the two literal first
trials. This calculation is a numerical design at fixed control values. It
retains the signed boundary rows and gauges. The outputs need independent
continuous residual bounds before they can reduce any certified radius.
"""
from pathlib import Path
import hashlib, importlib.util, json, sys
import numpy as np
from numpy.polynomial import Polynomial
from r508_material_scalar import Scalar
from moderate_profiles import profiles

notes=Path(__file__).resolve().parents[1]
area=Path(sys.argv[1]).resolve()
stage=sys.argv[2]
pre='2026-12-07-e68bc6c3-'
eps=2.171e-7
cases=(-eps,0.,eps)
m=47
north=6.230920331077978

def module(name,path):
    s=importlib.util.spec_from_file_location(name,path)
    obj=importlib.util.module_from_spec(s)
    s.loader.exec_module(obj)
    return obj

def read(name):
    return json.loads((area/name).read_text())

def trials():
    names=['negative-newton','unit-shell']
    sums=['08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10',
          'ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0']
    v=[]
    for name,sha in zip(names,sums):
        q=(area/(name+'.bin')).read_bytes()
        if hashlib.sha256(q).hexdigest()!=sha:raise ValueError(name)
        v.append(np.frombuffer(q,dtype='<f8'))
    return np.array(v)

inp=module('physical_input',notes/(pre+'R580-material47-responses.py'))
header=read('directional-head.json')
grid=np.array(header['grid'])
n=len(grid)
if n!=19602 or header['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':raise ValueError('different reference')
rows=trials()
raw_y=rows[:,:-2].reshape(2,n,m)
eta=rows[:,-2]/16
kw=rows[:,-1]

def quintics(y,x,p0,p1,q0,q1):
    h=np.diff(x)[:,None]
    f=p0*h;g=p1*h;u=q0*h*h;v=q1*h*h
    b=y[1:]-y[:-1]-f-u/2;c=g-f-u;d=v-u
    return np.stack((y[:-1],f,u/2,10*b-4*c+d/2,-15*b+7*c-d,6*b-3*c+d/2),axis=1)

def values(co,ii,t):
    q=co[ii,-1].copy()
    for k in range(co.shape[1]-2,-1,-1):q=q*t[:,None]+co[ii,k]
    return q

def primitive3(coeff):
    st=np.arange(1,coeff.shape[1]+1)[None,:,None]
    return coeff/st,coeff/(st*(st+1))

def design_load():
    original=Scalar(str(area/'meta.json'),str(area/'jets.bin'))
    tt=original.times
    j=np.arange(m)
    ns=512
    x=(np.arange(ns)+.5)*np.pi/ns
    y=np.arctan2((1-.43**2)*np.sin(x),(1+.43**2)*np.cos(x)-.86)
    jy=3*(1+.43**2+.86*np.cos(y))/(1-.43**2)
    jjy=-3*.86*np.sin(y)*jy/(1-.43**2)
    def basis(k,z,factor,change):
        l=k[:,None]
        cc=np.cos(l*z);v=-l*np.sin(l*z)
        return [cc,v*factor,-l*l*cc*factor**2+change*v]
    bs=basis(np.arange(original.jets.shape[1]),y,jy,jjy)
    hs=basis(j,x,3,0)
    weights=hs[0].T/ns
    h_old=np.diff(tt)[:,None]
    jo=original.jets
    old=quintics(jo[:,:,0],tt,jo[:-1,:,1],jo[1:,:,1],jo[:-1,:,2],jo[1:,:,2])
    cp,cv=primitive3(old)
    shape=Polynomial([0,0,0,1,-3,3,-1])
    modes=[shape,shape*Polynomial([-1,2])]
    beta=[original.ca.c,original.cb.c]
    Lb=6-5.05
    form=module('old_hermite',notes/'2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py')
    hp=[];ends=[]
    for h in raw_y:
        pp,qq=form.slopes(h,grid,header['anchor'])
        for d in (pp,qq):
            k=header['anchor'];d[k-1,1]=d[k,0]=(d[k-1,1]+d[k,0])/2
        pol=quintics(h,grid,pp[:,0],pp[:,1],qq[:,0],qq[:,1])
        powers=np.arange(1,6)[None,:,None]
        gp=pol[:,1:]*powers
        hp.append((pol,gp,gp[:,1:]*powers[:,:-1]))
        ends.append(pp[[0,-1],[0,1]])
    met=np.fromfile(area/'newton-metric.bin',dtype='<f8').reshape(11906,57)
    ab=met[:,:2]
    mc=[met[:,l:r,None] for l,r in ((2,11),(11,20),(20,29),(29,39),(39,48),(48,57))]
    clk=np.array(read('ritz-clock.json'))
    allc=np.memmap(area/'ritz-coefficients.bin','<f8','r',shape=(len(clk),8,97,4))
    col=np.array(allc[clk[:,2].astype(int),7,:m,:3]).transpose(0,2,1)
    field_base=np.zeros((n,m))
    for a,b in ((0,25),(25,47)):
        c,d=inp.streams(a)
        inp.loadpart(grid,c,d,field_base[:,a:b]);del c,d
    cap,_=inp.polar()
    field_base[[0,-1]]+=cap
    loads=np.broadcast_to(field_base,(3,n,m)).copy()
    points=np.unique(np.r_[tt,grid,ab[:,0],ab[-1,1],clk[:,0],clk[-1,1],
                        north-np.array([1/16+p*(7/32)+s/32 for p in (0,1,3,4) for s in (0,1)])/64])
    cuts=np.stack((points[:-1],points[1:]),1)
    zn,wn=np.polynomial.legendre.leggauss(7)
    hold=np.zeros(m);hold[:4]=[2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523]
    A,Aa,Aaa=[(hold@g)[None,:] for g in hs]
    mW=1e20
    for st in range(0,len(cuts),24):
        left,right=cuts[st:st+24].T
        seg=right-left
        t=((left+right)[:,None]/2+seg[:,None]*zn/2).ravel()
        wt=(seg[:,None]*wn/2).ravel()[:,None]
        ids=[np.searchsorted(g,t,side='right')-1 for g in (tt,grid,ab[:,0],clk[:,0])]
        ii,ih,im,ic=ids
        dh=t-tt[ii];u0=dh/(tt[ii+1]-tt[ii])
        q=values(old,ii,u0);p=original.p.c[ii]+dh[:,None]*values(cp,ii,u0)
        v=original.v.c[ii]+dh[:,None]*original.p.c[ii]+dh[:,None]**2*values(cv,ii,u0)
        u=np.clip((t-5.05)/Lb,0,1)
        for b,poly in zip(beta,modes):
            rate=poly.integ()(u)*Lb
            q+=poly(u)[:,None]*b;p+=rate[:,None]*b
            v+=(poly.integ(2)(u)*Lb**2+np.maximum(t-6,0)*rate)[:,None]*b
        v,p,q,az,aa,pa=v@bs[0],p@bs[0],q@bs[0],v@bs[1],v@bs[2],p@bs[1]
        sm=(2*(t-ab[im,0])/(ab[im,1]-ab[im,0]))-1
        wi,u,k,g,gu,gg=[values(poly,im,sm) for poly in mc]
        W=2*v-wi*(p*p+az*az);X=wi*(q-u*p)-1;C=wi*(aa+u*p)-1;M=wi*(pa-u*az)
        K=k*wi;F=X*C-M*M-K*W;J=W**(-1.5)
        mW=min(mW,float(W.min()))
        gh=grid[ih+1]-grid[ih];sh=(t-grid[ih])/gh
        jets=[]
        for yp,dp,qp in hp:
            z=values(yp,ih,sh);ph=values(dp,ih,sh)/gh[:,None];qh=values(qp,ih,sh)/gh[:,None]**2
            jets.append(np.array([z@hs[0],ph@hs[0],z@hs[1],qh@hs[0],ph@hs[1],z@hs[2]]))
        jj=(2*(t-clk[ic,0])/(clk[ic,1]-clk[ic,0]))-1
        exterior=values(col,ic,jj)
        shell=np.zeros((3,len(t),1))
        active=(t>north-(1/16+4*7/32+1/32)/64)&(t<north-1/16/64)
        if np.any(active):
            shell[:,active,0]=np.array([profiles(z,north)[0] for z in t[active]]).T
        d,dt,dtt=shell
        for ci,xi in enumerate(cases):
            z,zp,za,zpp,zpa,zaa=jets[0]+xi*jets[1]
            z=z+xi*d*A;zp=zp+xi*dt*A;za=za+xi*d*Aa
            zpp=zpp+xi*dtt*A;zpa=zpa+xi*dt*Aa;zaa=zaa+xi*d*Aaa
            amplitude=eta[0]+xi*eta[1]
            gm=g*amplitude+xi*d;gm1=gu*amplitude+xi*dt;gm2=gg*amplitude+xi*dtt
            em=np.expm1(-2*gm);wf=(1+em)*wi
            dx=em*(X+1)+wf*(zpp-u*zp-gm1*(p+zp))
            dc=em*(C+1)+wf*(zaa+u*zp+gm1*(p+zp))
            dm=em*M+wf*(zpa-u*za-gm1*(az+za))
            dw=2*z-em*wi*(p*p+az*az)-wf*(zp*(2*p+zp)+za*(2*az+za))
            dk=em*K-wf*gm2
            df=C*dx+X*dc-2*M*dm+dx*dc-dm*dm-K*dw-dk*(W+dw)
            wj=np.expm1(2*gm-1.5*np.log1p(dw/W))
            body=((df*(1+wj)+F*wj)*J/wi)@weights
            body+=exterior*(kw[0]+xi*kw[1])
            np.add.at(loads[ci],ih,body*wt*(1-sh[:,None]))
            np.add.at(loads[ci],ih+1,body*wt*sh[:,None])
    ports=inp.read('material47-polar-design.json')['ports']
    for side,p in enumerate(ports):
        v=np.array(p['v']);curve=np.array(p['p']);jac=np.array(p['J']);r=np.array(p['radial'])
        q=np.arange(len(v));D=(r[abs(j[:,None]-q)]+r[j[:,None]+q])/2
        for k,xi in enumerate(cases):
            z=raw_y[0,-1 if side else 0]+xi*raw_y[1,-1 if side else 0]
            dp=ends[0][side]+xi*ends[1][side]
            a=eta[0]+xi*eta[1]
            dc=jac[:,:m]@z+2*p['mass']*a*(curve-jac@v)
            slope=-dc.copy();slope[:m]+=dp
            loads[k,-1 if side else 0]+=(1 if side==0 else -1)*(D@slope)
    if not np.isfinite(loads).all() or mW<.62:raise ValueError('invalid physical trial')
    np.save(area/'nonlinear-low-forces.npy',loads)
    print('R596_NONLINEAR_NODAL_DESIGN',json.dumps(dict(signedMax=np.max(abs(loads),axis=(1,2)).tolist(),minW=mW,
          sourceSha=hashlib.sha256(loads.tobytes()).hexdigest())),flush=True)

def select():
    file=notes/(pre+'R580-material47-block-design.py')
    src=file.read_text()
    if hashlib.sha1(b'blob '+str(len(src.encode())).encode()+b'\0'+src.encode()).hexdigest()!='f507a536a3c68a4dd0721f2ba91134c22a54d39c':raise ValueError('meridian factorization source')
    lo=src.index('for first,last in (');hi=src.index('ports=inputs.read(',lo)
    src=src[:lo]+"""force=np.transpose(np.load(area/'nonlinear-low-forces.npy'),(1,2,0))
"""+src[hi:]
    lo=src.index('target=np.zeros(');hi=src.index('params=np.linalg.solve(',lo)
    src=src[:lo]+"""target=np.empty((2,3))
for kk,x in enumerate(cases):
    base=rows[0]+x*rows[1]
    h=base[:-2].reshape(ng,e)
    target[:,kk]=[-150339791332564632726461/2**128-h[0,0]+h[-1,0],
                  -29756493648893159442542/2**128-g@h[header['anchor']]]
"""+src[hi:]
    # The identical unshifted block factors serve all three new loads and
    # both original bordered columns in a single elimination.
    for before,after in [
      ('right[:,:2]','right[:,:3]'),('right[:,2:]','right[:,3:]'),
      ('sol[:,:4],sol[:,4:]','sol[:,:5],sol[:,5:]'),('border[:,2:]','border[:,3:]'),
      ('np.zeros((e,4))','np.zeros((e,5))'),('front[:,2]','front[:,3]'),
      ('bt[:,:2]','bt[:,:3]'),('bt[:,2]','bt[:,3]'),('np.empty((ng,e,4))','np.empty((ng,e,5))'),
      ('M[:,2:],M[:,:2]','M[:,3:],M[:,:3]'),('Y[:,:,2:]','Y[:,:,3:]'),
      ("enumerate(('negative-newton','unit-shell'))","enumerate(('negative','center','positive'))")]:
        if src.count(before)!=1:raise ValueError(before)
        src=src.replace(before,after)
    lo=src.index('    result.tofile(')
    src=src[:lo]+"""    result.tofile(area/('newton-increment-'+str(k)+'.bin'))
    print('R596_NEW_LOW_CORRECTION',k,hashlib.sha256(result.tobytes()).hexdigest(),float(np.linalg.norm(result[:-2])),result[-2:].tolist(),flush=True)
"""
    exec(compile(src,str(file),'exec'),dict(globals(),__file__=str(file)))

if stage=='loads':design_load()
elif stage=='select':select()
else:raise ValueError('stage')
