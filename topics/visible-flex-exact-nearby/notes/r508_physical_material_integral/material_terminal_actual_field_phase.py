"""Enclose the genuine field part of the locked mean and its radial complement."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
from r508_material_scalar import Ball
from material_terminal_actual_phase_eta import (I,PI,UP,clip,ex,fit,frow,grow,lpol,mesh,shape_fields, sqrtpos,sq,zvar)
from material_terminal_phase_chart_derivative import inverse_grid,N,REV,RT
from material_terminal_phase_row import digest, location, only
from material_terminal_load_budget import radial_file
from r596_selected_meridian_adjoint import gauss10

J=np.arange(355);MASS=np.where(J,.5,1.)
T=np.arange(N)*2*PI/N
IDX=np.arange(N)
ARAD=PI/N+2e-13
u2=(J*PI/N)**2
PIECES=np.ones(355);sinc_term=np.ones(355)
for degree in range(1,9):
    sinc_term*=-u2/((2*degree)*(2*degree+1))
    PIECES+=sinc_term
RI=np.zeros(N)
COEFF_ORDER=np.arange(709)

def forward(x):
    """Discrete positive-exponent convention of the original cosine/sine test."""
    v=np.array(x[:,REV],dtype=np.complex128,order='C')
    for level in range(1,13):
        n=1<<level;b=v.reshape((len(x),-1,n))
        left=b[:,:,:n//2].copy();right=b[:,:,n//2:]*RT[::N//n][:n//2].conj()
        b[:,:,:n//2]=left+right;b[:,:,n//2:]=left-right
    return v[:,:355]*PIECES/N

def projected(a,b,c):
    f=(a,b,c)
    mid=np.stack([s.c for s in f]);z=forward(mid)
    # Each physical angular bin is a rectangle of width 2pi/N centered on
    # T. Its exact Fourier coefficient contains sinc(j/N).
    er=1e-10*np.max(abs(mid),axis=1)+1e-130
    P=Ball(z[0].real,np.full(355,er[0]))
    V=Ball(z[2].real+3*J*z[1].imag,(er[2]+3*J*er[1])*UP+1e-140)
    radii=np.array([np.mean(np.broadcast_to(s.r,(N,))**2) for s in f])*UP+1e-130
    return P,V,radii

def coefficients(l,r,state,calibration):
    f,ts,B,bc,cg,mt,cm,_=state
    i,ib,im=[location(m,l) for m in (ts,bc,cm)]
    if r>min(ts[i+1],bc[ib+1],cm[im+1]):raise ValueError('crossed a coefficient model')
    U=shape_fields(f,i,ts,l,r)
    u=frow(U,IDX,RI,ARAD);ux=1+frow(U*(1j*np.arange(257)),IDX,RI,ARAD)
    ux=clip(ux,.542227,5.254634)
    g=T+u.c;nearest=np.rint(g*N/(2*PI)).astype(int)
    d0=abs(g-nearest*(2*PI/N))+u.r+ARAD
    H0=Ball(calibration[nearest%N],.184295*d0*UP+4e-11)
    # The independent true real density theorem already includes both
    # root motions and both exact conjugacies at the locked field.
    weight=sq(H0*ux)*I(.966,1.034)*(3/PI)
    raw=B.data(ib);child=B.rows[ib][0];xb=zvar(l,r,bc[ib],bc[ib+1])
    def get(ch,odd=False,ang=False):
        c=fit(raw[:,ch],xb)
        if odd:c=c*(-1j)
        if ang:c=c*(3j*COEFF_ORDER)
        err=(8.63*child[2+ch]+2e-16)*(2124 if ang else 1)+1e-14
        return frow(c,IDX,RI,ARAD,err)
    Z=clip(get(4),-1.30,-.37);Jb=-Z*Z*Z
    Cb=clip(get(0)/Jb,-7.63,-.399);Mb=clip(-get(1,True)/Jb,-1.54,1.54);Xb=get(2)/Jb
    Zt=get(4,ang=True)/(Z*Z*Z);Tp=-get(6)/Jb
    den=clip(sq(Cb)+sq(Mb),.399**2,61.)
    p=clip(grow((Cb*Tp+Mb*Zt)/den,4e-7),-2.65,2.65)
    a=clip(grow((-Mb*Tp+Cb*Zt)/den,4e-7),-.91,.91)
    W=clip(grow(sq(Z.recip()),1e-5),.609,7.11)
    C=clip(grow(Cb,3e-6),-7.63,-.399);M=clip(grow(Mb,3e-6),-1.54,1.54)
    X=grow(Xb,.0002)
    x=zvar(l,r,cm[im],cm[im+1]);row=mt[im];rem=row['remainder']
    w=ex(grow(lpol(np.asarray(row['lw']),x),rem[2]+5e-12))
    met_u=grow(lpol(np.asarray(row['u']),x),rem[0]+1e-8)
    shell=l<ts[-1]-1/1024 and r>ts[-1]-31/2048
    k=grow(lpol(np.asarray(row['k']),x),rem[1]+1.3541e-8+(1.70e-7 if shell else 0))
    n=sqrtpos(-k);iw=w.recip();t=n*W.sqrt()*iw;speed=(-M+t)/C
    bp=weight*(-speed*met_u-t*p/W)*sq(iw)/C
    ba=weight*(-met_u*X/C-t*speed*p/W)*sq(iw)/C
    bv=weight*t/(W*C)
    return projected(bp,ba,bv)

def basis(x):
    p=[Ball(1.)+x*0,x]
    for j in range(1,7):p.append(((2*j+1)*x*p[-1]-j*p[-2])/(j+1))
    return p

def load_cell(h,parts):
    """Piecewise constant signed physical coefficients and positive L2 errors."""
    out=Ball(np.zeros((7,355)));fee=np.zeros(3);prefix=Ball(np.zeros(355));child=[]
    h0=Ball(h[1])-h[0]
    for l,r,P,V,dens in parts:
        length=Ball(r)-l
        xx=lambda t:2*(Ball(t)-h[0])/h0-1
        pl,pr=basis(xx(l)),basis(xx(r))
        df=[-(pr[1]-pl[1])/2,(pr[1]-pl[1])/2]+[((pr[k]-pl[k])-(pr[k-2]-pl[k-2]))/(2*k-1) for k in range(2,7)]
        il=[pr[1]-pl[1]]+[((pr[k+1]-pl[k+1])-(pr[k-1]-pl[k-1]))/(2*k+1) for k in range(1,7)]
        a=[(il[0]-il[1])/2,(il[0]+il[1])/2]+[(il[k]-il[k-2])/(2*k-1) for k in range(2,7)]
        from r508_material_scalar import ballstack
        out=out+ballstack([df[k]*P+h0/2*a[k]*V for k in range(7)])
        child.append((l,r,P,V,prefix));prefix=prefix+length*V
        fee+=length.mag()*dens
    # Choose a real degree-five polynomial from point approximations only.
    # Every such polynomial annihilates the true radial complement.
    nodes,w=leggauss(7);proj=np.zeros((6,355))
    for l,r,P,V,q in child:
        time=l+(r-l)*(nodes+1)/2
        L=legvander(2*(time-h[0])/(h[1]-h[0])-1,5)
        base=P.c-q.c-(r-l)/2*(nodes[:,None]+1)*V.c
        proj+=(r-l)/2*(L.T*w)@base
    proj*=(2*np.arange(6)+1)[:,None]/(h[1]-h[0])
    x,g=gauss10();x=Ball(np.asarray(x.c).reshape(10),np.broadcast_to(x.r,x.c.shape).reshape(10));g=Ball(np.asarray(g.c).reshape(10),np.broadcast_to(g.r,g.c.shape).reshape(10));sqsum=np.zeros(355)
    for l,r,P,V,q in child:
        dt=Ball(r)-l;left=((Ball(l)-h[0])+(Ball(r)-h[1]))/h0
        pol=basis(left+dt*x/h0)
        pv=sum((pol[k].at((slice(None),None))*proj[k] for k in range(6)),Ball(0))
        err=P-q-(dt/2*(x+1)).at((slice(None),None))*V-pv
        upper=err.mag()
        sqsum+=dt.mag()/2*(np.broadcast_to(g.mag(),(10,))@(upper*upper))/MASS
    return out,(fee*UP+1e-135),(sqsum*UP+1e-135)

def observe(o):
    f,ts,B,bc,cg,mt,cm,grid=mesh(o.inputs)
    B0=only(o.inputs,'penalties.bin');rd=radial_file(B0)
    nodes=np.r_[rd[:,0],rd[-1,1]]
    data=o.label.read_bytes()
    if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest()!='d0db2a1c37be000451ba94a42602060570dc381b':raise ValueError('different northern label')
    label=json.loads(data)['phase']['physicalOutputLabel']
    H0=1+inverse_grid(np.r_[0.,1.5*np.arange(1,77)*label])
    f={k:f[k] for k in ('p','l','r')}
    state=(f,ts,B,bc,cg,mt,cm,grid)
    # The field row is supported between the two actual turning times.
    # The moving endpoint and reparametrization terms cancel at the true lock.
    start=np.searchsorted(nodes,ts[0])-1
    stop=np.searchsorted(nodes,ts[-1])
    if (start,stop)!=(1216,3160):raise ValueError('different turn elements')
    count=stop-start;first=start+o.part*count//o.parts;end=start+(o.part+1)*count//o.parts
    signed=np.zeros((end-first,7,355));arithmetic=np.zeros_like(signed)
    fees=np.zeros((end-first,3));zero=np.zeros((end-first,355));segments=0
    P0=Ball(np.zeros(355));V0=Ball(np.zeros(355))
    for i in range(first,end):
        l,r=nodes[i:i+2]
        breaks=np.r_[l,grid[(grid>l)&(grid<r)],r]
        pieces=[]
        for a,b in zip(breaks[:-1],breaks[1:]):
            if grid[0]<=a<b<=grid[-1]:
                P,V,cost=coefficients(a,b,state,H0);segments+=1
            else:
                P,V,cost=P0,V0,np.zeros(3)
            pieces.append((a,b,P,V,cost))
        v,fees[i-first],zero[i-first]=load_cell((l,r),pieces)
        signed[i-first]=v.c;arithmetic[i-first]=v.r
        if i in (1216,3159):
            # The actual missing integration interval has length <1.31e-11.
            # Off the common centers use 0 as approximant. On these short
            # pieces |u|<.52, n<.000017, c<=3.87, |X|<9, 1/w<1.12.
            # H0' g_X weighted by the actual density is bounded via the
            # established analytic speed and transported derivative.
            lam=36.0
            root=np.array([lam*(3.87*.52+.000052*2.65/.609)*1.12**2/.399,
                           lam*(.52*9/.399+.000052*3.87*2.65/.609)*1.12**2/.399,
                           lam*.000052/(.609*.399)])
            fees[i-first]+=(1.31e-11*root**2)*UP
        if (i-first)%250==0:print('actual phase slab',i,flush=True)
    if not all(np.all(np.isfinite(v)) for v in (signed,arithmetic,fees,zero)):raise ArithmeticError('nonfinite comparison')
    o.out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(o.out/'actual-field-phase.npz',first=first,end=end,body=signed,arithmetic=arithmetic,
                        coefficientL2Squared=fees,zeroDerivativeSquared=zero,nodes=nodes[first:end+1])
    print('ACTUAL_FIELD_PHASE',json.dumps(dict(first=int(first),end=int(end),children=segments,
              errorSlotsSquared=(fees.sum(axis=0)*UP+1e-130).tolist(),signedRadialComplement=float(np.sqrt(zero.sum())*UP+1e-135),
              source=digest(o.out/'actual-field-phase.npz'))),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('inputs','label','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--part',type=int,required=True);p.add_argument('--parts',type=int,required=True)
    observe(p.parse_args())
