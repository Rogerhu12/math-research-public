"""Directed amplitude phase mean, retaining the common northern angular weight."""
import argparse,bisect,json,math
from pathlib import Path
import numpy as np
from material_terminal_phase_row import digest,only,location
from material_terminal_phase_chart_derivative import inverse_grid,N
from material_terminal_moments import Bank
from r508_material_scalar import Ball
from material_terminal_phase_radial_complement import fit

PI=3.141592653589794
TAU=2*PI
UP=1.0000000001
J=np.arange(709)
NORM_RADIUS=.00327

def I(l,h): return Ball.endpoints(np.asarray(l),np.asarray(h))
def grow(x,r):return Ball(x.c,(x.r+r)*UP+1e-140)
def clip(x,l,h):
    lo=np.maximum(x.c-x.r,l);hi=np.minimum(x.c+x.r,h)
    if np.any(lo>hi):raise ArithmeticError('incompatible physical intervals')
    return I(lo,hi)
def sq(x):
    a,b=x.c-x.r,x.c+x.r
    return I(np.maximum(np.maximum(a,-b),0.)**2*(1-2e-14),np.maximum(abs(a),abs(b))**2*(1+2e-14)+1e-135)
def ex(x): # all log radii are smaller than 1 on this compact interval
    if np.any(x.mag()>1):raise ValueError("log-radius argument")
    y=Ball(1.);z=Ball(1.)
    for i in range(1,23):
        z=z*x/i;y=y+z
    return grow(y,2e-23)
def span(x):return (x.c-x.r)*(1.),(x.c+x.r)*(1.)
def magco(x):return 2*np.sum(x,axis=-1)*(1+1e-11)+1e-134
def frow(p,idx,off,rad,noise=0):
    # Cubic coefficient balls already span the time cell; evaluate the
    # linear angular interpolant at the approximate inverse ordinate.
    k=np.arange(p.c.shape[-1])
    cc=p.c
    ss=inverse_grid(cc);dd=inverse_grid(cc*(1j*k))
    L=magco(abs(cc)*k*k)
    eps=magco(np.broadcast_to(p.r,cc.shape))
    amp=magco(abs(cc))
    d=dd[idx];s=ss[idx]+off*d
    e=eps+noise+3e-11*(1+amp)+abs(d)*rad+.5*L*(abs(off)+rad)**2
    return Ball(s,e*UP+1e-130)
def lpol(box,x):
    bounded=I(box[:,0],box[:,1])
    a=bounded.at(-1)
    for j in range(len(box)-2,-1,-1):a=a*x+bounded.at(j)
    return a
def zvar(l,r,base,end):
    if not base<=l<r<=end:raise ValueError((l,r,base,end))
    a=((Ball(l)-base)+(Ball(r)-end))/(Ball(end)-base)
    h=(Ball(r)-l)/(Ball(end)-base)
    return grow(a,h.mag())
def mesh(root):
    arc=only(root,'graded-physical-charts.npz')
    raw=only(root,'all-clock.ndjson')
    if digest(arc)!='d3cd50b4da1bb4b886fbec59c02adcc21055b4b4b2ddcee01c73602ec1407186' or digest(raw)!='279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a':raise ValueError('chart or metric changed')
    f=np.load(arc);ts=f['nodes']
    mt=sorted(map(json.loads,raw.read_text().splitlines()),key=lambda v:v['l'])
    cm=np.r_[[v['l'] for v in mt],mt[-1]['r']]
    arena=root/'banks';bank=Bank(list(arena.rglob('rows.bin')),arena/'ritz-clock.json',arena/'directional-head.json')
    if digest(arena/'ritz-clock.json')!='f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d':raise ValueError('different amplitude primitives')
    bc=np.r_[bank.starts,bank.rows[-1][0][1]];cg=np.r_[bank.clock[:,0],bank.clock[-1,1]]
    s,n=ts[[0,-1]]
    if s!=4.671418214845624 or n!=6.230920331077978:raise ValueError('different reference turns')
    grid=np.unique(np.r_[s+8e-12,s+.00014,n-.00014,n-8e-12,ts,cm,bc,cg])
    grid=grid[(grid>=s+8e-12)&(grid<=n-8e-12)]
    return f,ts,bank,bc,cg,mt,cm,grid
def fourth(a,v):
    c=a[-1]
    for b in a[-2::-1]:c=b+v*c
    return c
def sqrtpos(B):
    l,h=span(B)
    if np.any(h<0):raise ValueError('outside common negative clock')
    if np.any(l<=0):
        return I(0,np.sqrt(np.maximum(0,h))*UP+1e-100)
    return B.sqrt()
def shape_fields(f,j,ts,l,r):
    h=Ball(ts[j+1])-ts[j];v=(1+zvar(l,r,ts[j],ts[j+1]))/2
    y=Ball(f['p'][j]);yr=Ball(f['p'][j+1])
    d=yr-y;sl=h*f['l'][j];sr=h*f['r'][j]
    return fourth([y,sl,3*d-2*sl-sr,-2*d+sl+sr],v)
def pred_bounds(f,j,ts,l,r,yy,k):
    U=shape_fields(f,j,ts,l,r)
    base=k+inverse_grid(U.c);bound=magco(np.broadcast_to(U.r,U.c.shape))+3e-11
    if np.any(np.diff(np.r_[base,base[0]+TAU])<=0):raise ValueError('folded real chart')
    w=base[0]+np.mod(yy-base[0],TAU)
    i=np.clip(np.searchsorted(base,w,side='right')-1,0,N-1)
    a=base[i];b=np.r_[base[1:],base[0]+TAU][i]
    pos=(i+(w-a)/(b-a))*TAU/N
    idx=np.rint(pos*N/TAU).astype(int)
    off=pos-idx*(TAU/N)
    rad=(PI/N+2.22e-5+bound+35.591*(TAU/N)**2/8+2e-11)/.542227
    idx%=N;dx=1+frow(U*(1j*np.arange(257)),idx,off,rad)
    dx=clip(dx,.542227,5.254634)
    return idx,off,rad,dx*I(.99673,1.003277)
def control(l,r,cc):
    # g and g' are true coefficients per unit *unscaled* amplitude.
    u=cc
    x=zvar(l,r,u[0],u[1])
    gain=grow(fit(u[7:10],x),u[10])
    return gain/16

def root_weight(l,r,R,side):
    # Return the cell AVERAGE of 1/n. The product-of-sums formula
    # avoids subtracting two square roots in a one-ulp radial interval.
    if side==0:
        dl=(Ball(l)-R);dr=(Ball(r)-R);slope=I(20.501,20.574)
    else:
        dl=R-r;dr=R-l;slope=I(2.259,2.288)
    base=dl.sqrt()+dr.sqrt()
    return 2*(base*slope.sqrt()).recip()

def observe(o):
    f,ts,B,bc,cg,mt,cm,grid=mesh(o.inputs)
    if o.prepare:
        o.knots.write_text(json.dumps(grid.tolist()));return
    cuts=np.asarray(json.loads(o.metric.read_text()))
    if cuts.shape!=(len(grid)-1,8) or not np.array_equal(cuts[:,0],grid[:-1]) or not np.array_equal(cuts[:,1],grid[1:]):raise ValueError('new amplitude clock mismatch')
    fi={k:f[k] for k in ('p','l','r')}
    theta=np.arange(N)*(TAU/N)
    from hashlib import sha1
    b=o.label.read_bytes()
    if sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()!='d0db2a1c37be000451ba94a42602060570dc381b':raise ValueError('changed northern polynomial input')
    label=json.loads(b)['phase']['physicalOutputLabel']
    if len(label)!=76 or max(abs(x) for x in label)>.036:raise ValueError('unexpected northern label')
    jh=np.arange(1,77)
    H0=grow(Ball(1+inverse_grid(np.r_[0,1.5*jh*label])),.184295*PI/N+3e-11)
    # Unknown terminal readout stays fixed at each y during all time integration.
    H=sq(H0)*I(.9729,1.0272)
    scope=range(o.part*(len(grid)-1)//o.parts,(o.part+1)*(len(grid)-1)//o.parts)
    reg=Ball(np.zeros(N));sing=Ball(np.zeros(N))
    sums=np.zeros(6)
    S=grow(Ball(ts[0]),5e-12);T=grow(Ball(ts[-1]),5e-12)
    fmax=0.
    for it in scope:
        l,r,x0,x1,dd0,dd1,inc0,inc1=cuts[it]
        dt=Ball(r)-l
        gprime=I(x0,x1)/16; gsecond=I(dd0,dd1)/16;change=I(inc0,inc1)/16
        ib,ic,im,j=(location(g,l) for g in (bc,cg,cm,ts))
        if any(r>g[i+1] for g,i in zip((bc,cg,cm,ts),(ib,ic,im,j))):raise ValueError('unresolved model boundary')
        idx,off,rad,jac=pred_bounds(fi,j,ts,l,r,theta,theta)
        bank=B.data(ib);roll=B.rows[ib][0];xb=zvar(l,r,bc[ib],bc[ib+1])
        # Every true physical 4096-point uncertainty projects with price
        # 8.63; Bernstein gives 3*708 on the angular derivative of Z.
        # Complex tails use the original compact |Im X|=.07158 strip.
        sy=[]
        for ch,odd,angular in ((0,False,False),(1,True,False),(4,False,False),(6,False,False),(4,False,True)):
            c=fit(bank[:,ch],xb)
            if odd:c=c*(-1j)
            if angular:c=c*(3j*J)
            e=(8.63*roll[2+ch]+.0000000000000002)*(2124 if angular else 1)+1e-14
            sy.append(frow(c,idx,off,rad,e))
        D,Ss,Z,Tp,Zth=sy
        Z=clip(Z,-1.30,-.37)
        Jb=-Z*Z*Z; Cb=clip(D/Jb,-7.63,-.399);Mb=clip(-Ss/Jb,-1.54,1.54);Wb=sq(Z.recip())
        den=clip(sq(Cb)+sq(Mb),.399**2,61.)
        p=(Cb*(-Tp/Jb)+Mb*Zth/(Z*Z*Z))/den
        a=(-Mb*(-Tp/Jb)+Cb*Zth/(Z*Z*Z))/den
        # Complete explicit negative-band increment relative to R497,
        # including the narrow scalar and controlled metric. Only the five
        # low differential slots enter this pure amplitude variation.
        p=clip(grow(p,4e-7),-2.65,2.65);a=clip(grow(a,4e-7),-.91,.91)
        C=clip(grow(Cb,3e-6),-7.63,-.399);M=clip(grow(Mb,3e-6),-1.54,1.54);W=clip(grow(Wb,1e-5),.609,7.11)
        wtime=mt[im];xm=zvar(l,r,cm[im],cm[im+1]);er=wtime['remainder']
        w=ex(grow(lpol(np.array(wtime['lw']),xm),er[2]+5e-12))
        gain=control(l,r,B.clock[ic])
        shell=(l<ts[-1]-1/1024 and r>ts[-1]-31/2048)
        curvature=grow(lpol(np.array(wtime['k']),xm),er[1]+8.449e-13*max(abs(dd0),abs(dd1))+(1.70e-7 if shell else 0))
        n=sqrtpos(-curvature)
        if r<=ts[0]+.00014:
            ni=root_weight(l,r,S,0)
        elif l>=ts[-1]-.00014:
            ni=root_weight(l,r,T,1)
        else:
            ni=n.recip()
        iw=w.recip();rt=W.sqrt()
        speed=(-M+n*rt*iw)/C
        dM=-2*gain*M-gprime*a*sq(iw)
        dC=-2*gain*(C+1)+gprime*p*sq(iw)
        d0=n*rt*iw*gain*(-1+(sq(p)+sq(a))*sq(iw)/W)
        rv=jac*(-dM-speed*dC+d0)/C
        sv=jac*rt*iw/(2*C)
        reg=reg+rv*dt
        # On root patches ni is an average. Keep the full local sign in
        # the factor that multiplies it and never differentiate c1 error.
        direct=sv*gsecond*ni*dt
        if l>ts[0]+.00014 and r<ts[-1]-.00014:
            weight=sv*ni
            center=Ball(weight.c)
            alt=center*change+(weight-center)*gsecond*dt
            lo=np.maximum(direct.c-direct.r,alt.c-alt.r);hi=np.minimum(direct.c+direct.r,alt.c+alt.r)
            if np.any(lo>hi):raise ValueError('two signed integral enclosures disjoint')
            direct=I(lo,hi)
        sing=sing+direct
        fmax=max(fmax,rad)
        sums+=dt.mag()*np.array([np.mean(rv.mag()),np.mean((sv*gsecond).mag())*ni.mag(),
            np.mean(abs(rv.c)),np.mean(rv.r),np.mean(abs(direct.c))/dt.mag(),np.mean(direct.r)/dt.mag()])
    o.out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(o.out/'physical-eta-in-fixed-y.npz',reg=reg.c,regRad=reg.r,sing=sing.c,singRad=sing.r,
                       H0=H0.c,H0r=H0.r,first=scope.start,end=scope.stop,cells=len(grid)-1)
    trial=(H*(reg+sing)).sum()/N*(3/PI)
    print('ALIGNED_ETA',json.dumps(dict(first=scope.start,end=scope.stop,cells=len(grid)-1,
            provisional=[float(trial.c),float(trial.r)],positive=sums.tolist(),maxInverseBinRadius=fmax,
            state='R607 entire phase mean per unit 16 eta; actual turning-sliver amounts and final fixed-y join separately')),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--inputs',type=Path,required=True);a.add_argument('--knots',type=Path,required=True)
    a.add_argument('--metric',type=Path);a.add_argument('--label',type=Path);a.add_argument('--out',type=Path)
    a.add_argument('--prepare',action='store_true');a.add_argument('--part',type=int,default=0);a.add_argument('--parts',type=int,default=4)
    observe(a.parse_args())
