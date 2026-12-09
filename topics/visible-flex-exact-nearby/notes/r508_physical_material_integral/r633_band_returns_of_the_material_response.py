"""Two-sided Fourier leakage of the compensated material test and the true response equation."""
import argparse,hashlib,io,json,gzip,math
from fractions import Fraction as Fr
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from material_terminal_slab import Basis,PhysicalField,on_cell
from r508_material_scalar import Scalar,Ball
from r633_frozen_raw_coefficients import checked,cap,mx,UP,TINY,META,JETS,FIELD,GEO,CELLS

CLOCK='279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a'
SMOOTH='7323d79f4ef01e686c8cb260d9d1640dd57f913dda0ab103defa5594c5ea3a3c'
ORIGINAL='0787374bb9efac8e00570274697392b113b745217a05ccc02e6be518cd44c2b1'

def fees(values,degrees,parity,derivs,second,basis):
    # The chosen real Fourier coefficients are exact dyadics. Only evaluating
    # the trial on the true rectangular values needs an arithmetic enclosure.
    n=basis.n; half=n//2+1
    out=[]
    idx=np.arange(129)[:,None]*np.arange(half)[None,:]%n
    root=basis.root[idx]
    for z,p,d,g2 in zip(values,parity,derivs,second):
        vals=np.broadcast_to(z.c,(half,))
        ext=np.r_[vals,(-1 if p else 1)*vals[-2:0:-1]]
        a=np.fft.rfft(ext)/n
        co=(2*(-a.imag if p else a.real))[:129].copy()
        co[0]=0 if p else co[0]/2
        tab=root.imag if p else root.real
        prices={}
        err=np.broadcast_to(z.r,(half,))
        for m in degrees:
            c=co[:m+1];trial=c@tab[:m+1]
            mag=np.sum(np.abs(c))*UP+TINY
            lip=np.arange(m+1)@abs(c)
            g=np.max(np.abs(vals-trial)+err)+3e-12*(1+mag+np.max(abs(vals)))
            curv=(np.arange(m+1)**2)@abs(c)
            fill=min(np.pi/n*(d/3+lip),.5*(np.pi/n)**2*(g2/9+curv))
            prices[m]=float((g+fill)*UP+TINY)
        out.append(prices)
    return out

def beam_bounds(z,h):
    # Each coefficient is bounded on the entire time cell using |P_n|<=1.
    # Physical unnormalized cosine coefficients, with angular order 3j.
    p=[(z.at(0)+z.at(1))/2,(z.at(1)-z.at(0))/2]+[Ball(np.zeros_like(z.c[0])) for _ in range(5)]
    for k in range(2,7):
        c=z.at(k)/(2*k-1);p[k]=p[k]+c;p[k-2]=p[k-2]-c
    v=sum(a.mag() for a in p)
    d=sum((sum((p[k]*(2*(2*j+1))/h for k in range(j+1,7,2)),Ball(0.))).mag() for j in range(6))
    d=np.broadcast_to(d,v.shape)
    theta=v*3*np.arange(355)[:,None]
    return {(k):np.hypot(np.sum(d[k+1:],axis=0),np.sum(theta[k+1:],axis=0))*UP+TINY for k in range(129)}

def gradient_grams(z,width):
    field=Ball(z)
    p=[(field.at(0)+field.at(1))/2,(field.at(1)-field.at(0))/2]+[Ball(np.zeros_like(z[0])) for _ in range(5)]
    for k in range(2,7):
        a=field.at(k)/(2*k-1);p[k]=p[k]+a;p[k-2]=p[k-2]-a
    mass=np.full(355,.5);mass[0]=1.
    freq=3*np.arange(355)
    out={}
    def restrict(v,idx):
        return Ball(np.asarray(v.c)[idx],np.broadcast_to(v.r,np.shape(v.c))[idx])
    for band in (64,96,128):
        both=[]
        for high in (False,True):
            idx=(np.arange(355)>354-band)==high
            gram=[[Ball(0.) for _ in range(2)] for _ in range(2)]
            for k,u in enumerate(p):
                d=sum((p[j]*(2*(2*k+1))/width for j in range(k+1,7,2)),Ball(np.zeros_like(z[0])))
                for n in range(2):
                    for m in range(n+1):
                        un,um=[restrict(u,(idx,x)) for x in (n,m)]
                        dn,dm=[restrict(d,(idx,x)) for x in (n,m)]
                        g=((un*um*(freq[idx]**2)+dn*dm)*mass[idx]).sum()
                        gram[n][m]=gram[n][m]+g*width/(2*k+1)
            both.append([[float(x.c),float(x.r)] for x in [gram[0][0],gram[1][0],gram[1][1]]])
        out[str(band)]=both
    return out

def legendre_cells(z,left,right,l,r):
    left,right,l,r=map(lambda v:Fr(float(v)),(left,right,l,r))
    point=2*(l-left)/(right-left)-1;span=2*(r-l)/(right-left)
    L=[[Fr(1)],[Fr(0),Fr(1)]]
    for k in range(1,6):
        w=[Fr(0)]+[(2*k+1)*a/(k+1) for a in L[-1]]
        for j,x in enumerate(L[-2]):w[j]-=k*x/(k+1)
        L.append(w)
    cs=np.zeros((7,7));ds=np.zeros((7,7));dd=np.zeros((7,7))
    def row(poly):
        power=[sum((v*math.comb(t,j)*point**(t-j)*span**j for t,v in enumerate(poly) if t>=j),Fr(0)) for j in range(7)]
        return [float(sum((power[j]*math.comb(k,j)/math.comb(6,j) for j in range(k+1)),Fr(0))) for k in range(7)]
    for k,li in enumerate(L):
        cs[:,k]=row(li);ds[:,k]=row([j*li[j]*2/(right-left) for j in range(1,len(li))]);dd[:,k]=row([j*(j-1)*li[j]*4/(right-left)**2 for j in range(2,len(li))])
    lp=np.zeros_like(z);lp[0]=(z[0]+z[1])*.5;lp[1]=(z[1]-z[0])*.5
    for k in range(2,7):
        lp[k]+=z[k]/(2*k-1);lp[k-2]-=z[k]/(2*k-1)
    f=(3*np.arange(355))[:,None];t=(ds@lp.reshape(7,-1)).reshape(7,355,2)
    a=-(cs@lp.reshape(7,-1)).reshape(7,355,2)*f
    scale=np.sum(abs(z),axis=0)
    err=(1e-12*((np.max(np.sum(abs(ds),axis=1))*scale).sum(axis=0)
                      +(np.max(np.sum(abs(cs),axis=1))*scale*f).sum(axis=0))+TINY)
    tt=(dd@lp.reshape(7,-1)).reshape(7,355,2);ta=-t*f;aa=-(cs@lp.reshape(7,-1)).reshape(7,355,2)*f*f
    ee=(1e-12*((np.max(np.sum(abs(dd),axis=1))*scale).sum(axis=0)+(np.max(np.sum(abs(ds),axis=1))*scale*f).sum(axis=0)+(np.max(np.sum(abs(cs),axis=1))*scale*f*f).sum(axis=0))+TINY)
    return (t,a,err,0),(tt,ta,ee,0),(ta,aa,ee,1)

def joint_test(qc,vals,alpha,ub,qaer,bs,band):
    t,a,e,initial_parity=qc;n=bs.n;half=n//2+1
    ix=np.arange(355)[:,None]*np.arange(half)[None,:]%n;c=bs.root.real[ix];si=bs.root.imag[ix]
    ts=t.transpose(0,2,1)@(si if initial_parity else c);ass=a.transpose(0,2,1)@(c if initial_parity else si)
    qnorm=np.hypot(np.sum(abs(t),axis=1),np.sum(abs(a),axis=1))+e
    uv=[];use=32
    for d,p in zip(vals[2:5],(0,1,0)):
        v=np.broadcast_to(d.c,(half,));full=np.r_[v,(-1 if p else 1)*v[-2:0:-1]]
        co=np.fft.rfft(full)[:use+1]/n;coeff=np.array((-2*co.imag if p else 2*co.real))
        coeff[0]=0 if p else coeff[0]*.5
        uv.append(coeff@(si if p else c)[:use+1])
    err=qaer[3][use]+max(qaer[2][use],qaer[4][use])
    fields=[ts*uv[0]+ass*uv[1],ts*uv[1]+ass*uv[2]]
    price=[];allprice=[];signed=[]
    for row,F in enumerate(fields):
        j=(row+initial_parity)%2
        full=np.concatenate([F,(-1 if j else 1)*F[...,-2:0:-1]],axis=-1)
        coeff=np.fft.rfft(full,axis=-1)[...,:band+1]/n
        coeff=(-2*coeff.imag if j else 2*coeff.real);coeff[...,0]=0. if j else coeff[...,0]*.5
        low=coeff@(si if j else c)[:band+1]
        mag=np.sum(abs(coeff),axis=-1)*UP+TINY
        eps=1.e-9*(1+mag+(ub+err)*qnorm)+e*(ub+err)
        infl=1/(1-(np.pi*(354+use)/n)**2/2)*UP
        price.append(infl*(np.max(abs(F-low),axis=-1)+eps));allprice.append(infl*(np.max(abs(F),axis=-1)+eps))
        # Four physical quadrants reduce by parity. Derivative extrema lie
        # within half a mesh step of a stationarity test, including the reflected half.
        fl=np.min(F,axis=-1);fh=np.max(F,axis=-1)
        if j:fl,fh=np.minimum(fl,-fh),np.maximum(fh,-fl)
        pad=(infl-1)*np.max(abs(F),axis=-1)+infl*eps+(err+alpha*ub)*qnorm+TINY
        signed.append(np.stack([np.min(fl-pad,axis=0),np.max(fh+pad,axis=0)],axis=-1))

    addition=(err+alpha*ub)*qnorm+TINY
    return (np.max(np.hypot(*price)+addition,axis=0)*UP+TINY,
            np.max(np.hypot(*allprice)+addition,axis=0)*UP+TINY,
            np.stack([np.max(a+addition,axis=0)*UP+TINY for a in allprice],axis=-1),np.stack(signed,axis=1))

def radial_coefficients(V,e,m,g,force):
    w,u,ut=[Ball.endpoints(*m[k]) for k in ('w','u','q')]
    t=(w*w).recip()
    def field(i,j):
        return V[j][i].a[0]+Ball(0.,float(e[i,j]))
    v,p,z,pp,pz,zz=[field(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    W=cap(2*v-t*(p*p+z*z),g['W']/UP,7.278)
    J=(W*W.sqrt()).recip()
    C=t*(zz+u*p)-1;M=t*(pz-u*z);X=t*(pp-u*p)-1
    Wt=2*p-t*(2*p*pp+2*z*pz-2*u*(p*p+z*z))
    logJt=-1.5*Wt/W
    Ct=t*(field(1,2)+ut*p+u*pp)-2*u*(1+C)
    Mt=t*(field(2,1)-ut*z-u*pz)-2*u*M
    return dict(aTau=mx(-J*(Ct+logJt*C))*UP+TINY,
                bTau=mx(J*(Mt+logJt*M))*UP+TINY, cRaw=mx(-J*X)*UP+TINY,
                a=mx(-J*C)*UP+TINY,b=mx(J*M)*UP+TINY,Jw2=mx(w*w*J)*UP+TINY)

def angular_second(V,e,m,g,prior,force):
    from r508_material_inner import J as Jet
    w,u,q=[Ball.endpoints(*m[k]) for k in ('w','u','q')]
    t=(w*w).recip();a0=g['amin']/UP
    def physical_branch(extra):
        def jet(i,j):
            base=[V[j+d][i].a[0]+Ball(0.,float(extra[i,j+d])) for d in range(3)]
            return Jet(base[0],base[1],base[2]*.5)
        p=jet(1,0);z=jet(0,1)
        x=(jet(2,0)-p*u)*t-1;mixed=(jet(1,1)-z*u)*t;c=(jet(0,2)+p*u)*t-1
        return x,mixed,c,p,z
    x,b,c,p,z=physical_branch(e)
    c.a[0]=cap(c.a[0],-20.,-a0/g['J'])
    s1=(-2*b)/c;s2=x/c;kk=-q*t
    pressure=(2*p)*kk/c+(s2-1)*u
    angle=(2*z)*kk/c-s1*u
    xb,mb,cb,_,_=physical_branch(np.zeros_like(e))
    det=xb*cb-mb*mb
    ce=mx(t)*(float(e[0,2])+mx(u)*float(e[1,0]))*UP
    cm=a0/g['J']-ce
    if cm<=0:raise ValueError('smooth C lower bound')
    # Sign at all angles follows directly from the measured negative force/metric row
    # after transporting the determinant by the actual six scalar errors.
    ex=mx(t)*(float(e[2,0])+mx(u)*float(e[1,0]))*UP
    em=mx(t)*(float(e[1,1])+mx(u)*float(e[0,1]))*UP
    de=(ex*c.a[0].mag()+ce*x.a[0].mag()+2*em*b.a[0].mag()+ex*ce+em*em)*UP
    # A previously enclosed reciprocal of the full determinant suffices at all angles.
    neg=-1/prior['invDetB']+de
    if np.any(neg>=0.):raise ValueError('smooth determinant sign')
    det.a[0]=cap(det.a[0],-(force+7.278*mx(kk)+de)*UP-TINY,np.minimum(neg,-cm/(mx(w*w)*prior['Uref'])))
    ub=[(-s)*t/det for s in (cb,-mb,xb)]
    return [2*mx(z.a[2])*UP for z in [s1,s2,*ub,pressure,angle]]

def sample(AF,clock,l,r,e,g,wm):
    w,u,k,p,z,W,C,M,X,J,_,_=on_cell(AF,clock,l,r,physical=True)
    t=(w*w).recip()
    t0=t.rng();xb,mb,cb=X.rng(),M.rng(),C.rng()
    tt=t0+Ball(0.,g['ds']*g['iw']**2*UP+TINY)
    def metalim(x,y,f):
        return ((g['ds']*(x.mag()+f)+(1+g['ds'])*g['du']*g['iw']**2*y.mag())*UP+TINY)
    dx=metalim(xb,p.rng(),1);dm=metalim(mb,z.rng(),0);dc=metalim(cb,p.rng(),1)
    x=xb+Ball(0.,dx);m=mb+Ball(0.,dm);c=cb+Ball(0.,dc)
    ds=dx*cb.mag()+dc*xb.mag()+2*dm*mb.mag()+dx*dc+dm*dm
    # Original real F_b is certified to 1.885e-9 on the whole negative band.
    det=(k*t*W).rng()+Ball(0.,(ds+1.885e-9)*UP+TINY)
    lo,hi=det.hull()
    inv=cap(x*c-m*m,lo-(abs(lo)+1)*1e-13,hi+(abs(hi)+1)*1e-13).recip()
    ub=[-tt*y*inv for y in [c,-m,x]]
    xa=x+Ball(0.,g['iw']**2*(e[2,0]+g['u']*e[1,0])*UP)
    ma=m+Ball(0.,g['iw']**2*(e[1,1]+g['u']*e[0,1])*UP)
    ca=c+Ball(0.,g['iw']**2*(e[0,2]+g['u']*e[1,0])*UP)
    s1=-2*ma/ca;s2=xa/ca;ua=u.rng()+Ball(0.,g['du']*UP);kk=-Ball.endpoints(*wm['q'])*tt
    return [s1,s2,*ub,2*kk*(p.rng()+Ball(0.,e[1,0]))/ca+(s2-1)*ua,2*kk*(z.rng()+Ball(0.,e[0,1]))/ca-s1*ua]

def measure(root,cells,n):
    checked(root/'meta.json',META);checked(root/'jets.bin',JETS)
    clock=[json.loads(r) for r in checked(root/'all-clock.ndjson',CLOCK).splitlines()]
    eclock=np.asarray([m['r'] for m in clock])
    geo=json.loads(gzip.decompress(checked(root/'geo.zip',GEO,'full-material-coefficient-budgets.json.gz')))
    with np.load(io.BytesIO(checked(root/'actual-r607-bivariate-jets.npz',FIELD))) as e:
        nodes,reg,slv,sl,sr,cuts,low=[e[k] for k in ('nodes','regular','sleeve','sl','sr','lowGrid','low')]
    with np.load(io.BytesIO(checked(root/'two-tests17.zip',SMOOTH,'smooth.npz'))) as zz:
        zzraw=zz['polynomials'][:,0];first=int(zz['first']);assert np.all(zz['mask']) and np.array_equal(zz['nodes'],nodes[first:first+len(zzraw)+1])
    old=np.load(io.BytesIO(checked(root/'two-wave-hessians-and-radial-jumps.npz',ORIGINAL)))
    assert np.array_equal(nodes,old['nodes']) and np.array_equal(nodes,geo['nodes'])
    fixed=(root/'raw-path-all.jsonl').read_bytes()
    # The caller regenerates every continuous coefficient and first derivative with
    # the approved frozen reader. Lower-level providers may round the printed
    # upper bounds differently while preserving their interval proof.
    digest=hashlib.sha256(Path(__file__).with_name('r633_frozen_raw_coefficients.py').read_bytes()).hexdigest()
    if digest!='7251eaada0d15dd203cb54eab06ce03904ce83c18c7ebdb019012ba36db595d1':raise ValueError('different frozen physical coefficient reader')
    gdata={v['cell']:v for v in map(json.loads,fixed.splitlines())}
    if sorted(gdata)!=list(CELLS):raise ValueError('missing regenerated base intervals')
    from r633_frozen_raw_coefficients import CLOCK as TRUE_CLOCK
    mw=json.loads(checked(root/'r607-wave-clock.json',TRUE_CLOCK))
    mwends=np.array([z['r'] for z in mw])
    with np.load(io.BytesIO(checked(root/'negative.zip','2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a','negative-gauss-time-budgets.npz'))) as ng:
        nl,nr,nf=ng['left'],ng['right'],ng['upper'][0]
    Z=Scalar(root/'meta.json',root/'jets.bin');bs=Basis(n);half=n//2+1
    for key in ('v','dy','dyy','J','JJ'):
        z=getattr(bs,key);setattr(bs,key,Ball(z.c[...,:half].copy(),np.broadcast_to(z.r,z.c.shape)[...,:half].copy()))
    af=PhysicalField(Z,bs)
    from p24_wave_exterior import Angular
    from nonlinear_optical_exterior_mass import field_rows
    angles=Angular(Z,256)
    for i in cells:
        if i not in CELLS:raise ValueError('uncovered field interval')
        rec=gdata[i];alpha=rec['alpha']['alphaDelta'];ell=old['derivatives'][i]
        qnorm=np.hypot(ell[1],ell[2])*UP+TINY
        grams=gradient_grams(zzraw[i-first],Ball(nodes[i+1])-float(nodes[i]))
        f2=0.;f1=0.;fpeak=0.;physical_pieces=[]
        qtail=beam_bounds(Ball(zzraw[i-first]),Ball(nodes[i+1])-float(nodes[i]))
        g=geo['rows'][i]['G'];bigc=geo['rows'][i]['B']['X']+.010301
        F=(geo['rows'][i]['F'][1]+1.885e-9)*UP+TINY
        a0=g['amin']/UP
        signed=np.full((3,2,2,2),np.inf);signed[:,:,:,1]=-np.inf
        Vfull=np.zeros((2,2));Vt=np.zeros((2,2));Va=np.zeros((2,2));maxrho=np.zeros((3,2));maxw=np.zeros((3,2,2));mat=np.zeros((3,2,3));count=0
        for x,y,regime,v in rec['parts']:
            k=np.searchsorted(cuts,x,'right')-1;e=reg[i]+low[k]
            qj=int(np.searchsorted(nr,x,'right'));assert nl[qj]<=x<y<=nr[qj]
            fm=min(geo['rows'][i]['F'][1],nf[qj]+1.885e-9)*UP+TINY
            # Use the full-cell measured L1 only as an upper bound, with no proportional split.
            if x<sl[i]:e=e+slv[i,0]
            if y>sr[i]:e=e+slv[i,1]
            a=eclock[(x<eclock)&(eclock<y)];splits=np.r_[x,a,y]
            for l,r in zip(splits,splits[1:]):
                j=int(np.searchsorted(eclock,l,'right'));assert clock[j]['l']<=l<r<=clock[j]['r']
                wm=mw[int(np.searchsorted(mwends,l,'right'))];assert wm['l']<=l<r<=wm['r']
                vals=sample(af,clock[j],l,r,UP*e+TINY,g,wm)
                qc=legendre_cells(zzraw[i-first],nodes[i],nodes[i+1],l,r)
                S1=2*g['E']/a0*UP;S2=g['J']*bigc/a0*UP
                der1=(2*v['A_a']/a0+S1*v['log_a_a'])*UP
                der2=(v['A_a']/a0+S2*v['log_a_a'])*UP
                mods=(np.int64(2),np.int64(4),*range(8,129,8))
                w,iw,u=g['w'],g['iw'],g['u'];wt=w*w
                mp=wt*(geo['rows'][i]['B']['M']+.00001801)+u*w*.72
                aa=wt*(1+geo['rows'][i]['B']['C']+.00001001)+u*w*1.54
                wtheta=2*w*.72+2*iw**2*(w*1.54*mp+w*.72*aa)
                lc=v['log_a_a']+1.5*wtheta/g['W'];factor=2*g['K']*g['J']/a0
                d3=(factor*(mp+w*1.54*lc)+u*der2)*UP
                d4=(factor*(aa+w*.72*lc)+u*der1)*UP
                physical=field_rows(angles,wm['i'],l,r)
                cc=radial_coefficients(physical,e*UP+TINY,wm,g,fm)
                width=mx(Ball(float(r))-float(l));scaleF=min(cc['Jw2'],g['w']**2*g['J']*UP)*UP
                peak=scaleF*fm*UP+TINY
                one=scaleF*min(width*fm,geo['rows'][i]['F'][0])*UP+TINY
                two=min(width*peak**2,peak*one)*UP+TINY
                f2+=two;f1+=one;fpeak=max(fpeak,peak)
                physical_pieces.append(dict(l=float(l),r=float(r),force=float(fm),one=one,two=two,peak=peak,**cc))
                second=angular_second(physical,e*UP+TINY,wm,g,v,F)
                Q=fees(vals,mods,[1,0,0,1,0,0,1],[der1,der2]+[v['Uref_a']]*3+[d3,d4],second,bs)
                S1=min(S1,mx(vals[0])+np.pi/n*der1/3)*UP;S2=min(S2,mx(vals[1])+np.pi/n*der2/3)*UP
                lam=(2*g['K']+3*F/g['W'])*g['J']/a0*UP
                k3=(lam*1.54*g['w']+(1+S2)*g['u'])*UP
                k4=(lam*.72*g['w']+S1*g['u'])*UP
                for z,band in enumerate((64,96,128)):
                    jstar=3*(354-band)
                    fc=3*F/g['W']*g['J']/a0*g['w']*UP
                    x3=min(k3,Q[5][band]+fc*1.54);x4=min(k4,Q[6][band]+fc*.72)
                    lr=np.hypot(jstar*Q[0][band]+x3,jstar*Q[1][band]+x4)*UP
                    hr=np.hypot(1062*S1+k3,1062*S2+k4)*UP
                    lw=(1+alpha)*v['Uref']*qnorm
                    for m in (2,4,*range(8,band+1,8)):
                        err=(Q[3][m]+max(Q[2][m],Q[4][m]))*UP
                        choice=(alpha*v['Uref']+err)*qnorm+(v['Uref']+err)*qtail[band-m]
                        lw=np.minimum(lw,choice*UP+TINY)
                    hw=(1+alpha)*v['Uref']*qnorm*UP+TINY
                    direct,full,mom,interval=joint_test(qc[0],vals,alpha,v['Uref'],Q,bs,band)
                    if z==0:
                        Vfull=np.maximum(Vfull,mom)
                        signed[0,:,:,0]=np.minimum(signed[0,:,:,0],interval[:,:,0]);signed[0,:,:,1]=np.maximum(signed[0,:,:,1],interval[:,:,1])
                        for jj,(name,out) in enumerate([('t',Vt),('a',Va)],1):
                            _,_,hmom,hrange=joint_test(qc[jj],vals,alpha,v['Uref'],Q,bs,band)
                            derivative_price=(rec['alpha']['alpha_'+name]*v['Uref']+(1+alpha)*v['Uref_'+name])*qnorm
                            np.maximum(out,(hmom+derivative_price[:,None])*UP+TINY,out=out)
                            signed[jj,:,:,0]=np.minimum(signed[jj,:,:,0],hrange[:,:,0]-derivative_price[:,None])
                            signed[jj,:,:,1]=np.maximum(signed[jj,:,:,1],hrange[:,:,1]+derivative_price[:,None])
                    lw=np.minimum(lw,direct);hw=np.minimum(hw,full)
                    maxrho[z]=np.maximum(maxrho[z],[lr,hr])
                    maxw[z]=np.maximum(maxw[z],np.stack([lw,hw],axis=-1))
                    # a-weighted orthogonality permits the two ordinary Q returns.
                    mat[z]=np.maximum(mat[z],g['Amax']*np.stack([lr*lw,lr*hw+hr*lw,hr*hw],axis=-1)*UP+TINY)
                count+=1
        print(json.dumps(dict(cell=i,pieces=count,gaussBodySquared=min(f2*UP+TINY,fpeak*g['w']**2*g['J']*geo['rows'][i]['F'][0]*UP+TINY),gaussBodyL1=f1*UP+TINY,gaussBodyPeak=fpeak,physicalPieces=physical_pieces,intervalBounds=np.stack([np.nextafter(signed[:,:,:,0],-np.inf),np.nextafter(signed[:,:,:,1],np.inf)],axis=-1).tolist(),originalQGradientGram=grams,component=Vfull.tolist(),componentTau=Vt.tolist(),componentTheta=Va.tolist(),band=[64,96,128],source=maxrho.tolist(),test=maxw.tolist(),form=mat.tolist()),separators=(',',':')),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('cells',nargs='*',type=int);p.add_argument('--grid',type=int,default=4096)
    a=p.parse_args();measure(a.root,a.cells or CELLS,a.grid)
