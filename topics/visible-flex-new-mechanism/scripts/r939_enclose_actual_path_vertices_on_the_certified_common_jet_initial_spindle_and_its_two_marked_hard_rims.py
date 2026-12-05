"""True position boxes for a short-chord metric graph on the exactly shared-jet sphere."""
import numpy as np
from fractions import Fraction as Q
from flint import arb

import r939_classify_only_the_remaining_stationary_wide_center_sections_and_the_native_endpoint_by_exact_radial_products_and_certified_midangle_jets as src
import r939_compare_the_exact_analytic_rolling_receiver_to_its_stored_meridian_constants_and_transport_all_six_support_traces as analytic
import r939_make_all_two_jet_interfaces_of_the_initial_rolling_widths_exactly_common_and_bound_the_new_complete_closed_sphere as stitch

f=src.f
world=src.world
I=f.I
ar=f.ar
yaw=src.yaw


def stack(v):
    return f.bits(v,axis=-1)


def array(x,n):
    return I(np.broadcast_to(x.l,(n,)),np.broadcast_to(x.h,(n,)))


def vdot(a,b):
    return sum((a[...,j]*b[...,j] for j in range(3)),I(0))


def unit_normal(U,T):
    raw=stack([U[...,1]*T[...,2]-U[...,2]*T[...,1],U[...,2]*T[...,0]-U[...,0]*T[...,2],
               U[...,0]*T[...,1]-U[...,1]*T[...,0]])
    return raw/vdot(raw,raw).sqrt()[...,None]


def hard_native(w,ring,n,turn):
    # The stored native data use a full period split into count equal angular
    # cells. Evaluate the marked fraction of that period. Exact integer-node
    # evaluations preserve the supplied nodal positions/tangents.
    k = w.count*(Q(turn)/4)
    assert k.denominator==1 and w.count%n==0
    ids=(np.arange(n)*(w.count//n)+int(k))%w.count
    X,T,U=[I(w.table[ring,ids,a,b]) for a,b in [(0,0),(1,0),(0,1)]]
    N=unit_normal(U,T)
    return X,N


def cap_sites(n,turn,S,h,H,theta,yawangle):
    """Analytic spherical-disk material positions, then the real spatial yaw."""
    S,h,H,theta,yawangle=map(arb,[S,h,H,theta,yawangle])
    phase=(arb(int(turn.numerator))/int(turn.denominator)-1)*arb.pi()/2
    # The stored cap's material phase is -pi/2+turn*pi/2. Its independent
    # spatial quarter turn sends (x,y) to (-y,x).
    sy,cy=yawangle.sin(),yawangle.cos()
    st,ct=theta.sin(),theta.cos()
    poss=[];norms=[]
    for j in range(n):
        u=2*arb.pi()*j/n+phase
        x=st*u.cos();y=st*u.sin()
        b=(1-y*y).sqrt();d=(1-h*h*y*y).sqrt();w=(x/ct).atan()/h
        # Direct elliptic-E Taylor expansion, uniform even at h=1 because
        # |sin eta|<=sin(theta)<1.  Absolute tail <= |eta| * v^m/(1-v).
        eta=y.asin();sn=eta.sin();cs=eta.cos()
        moment=eta;val=eta;power=arb(1);coef=arb(1)/2
        for m in range(1,65):
            moment=((2*m-1)*moment-sn**(2*m-1)*cs)/(2*m)
            power*=h*h
            val-=coef*power*moment;coef*=arb(2*m-1)/(2*m+2)
        ratio=(h*y)**2;tail=abs(eta)*ratio**65/(1-ratio)
        integ=val+(-tail).union(tail)
        X=-S*integ;Y=S*h*b*w.sin();Z=H+S*h*(b*w.cos()-1)
        nx=-h*y;ny=d*w.sin();nz=d*w.cos()
        poss.append([ar.arbI(cy*X-sy*Y),ar.arbI(sy*X+cy*Y),ar.arbI(Z)])
        norms.append([ar.arbI(cy*nx-sy*ny),ar.arbI(sy*nx+cy*ny),ar.arbI(nz)])
    def packed(rows):
        return I(np.array([[q.l for q in row] for row in rows]),np.array([[q.h for q in row] for row in rows]))
    return packed(poss),packed(norms)


class Initial:
    def __init__(self,args,cfg):
        archive=yaw.outer.before.Archive(args.input/'enlarged_return')
        family=archive.summary['families'][2];params=family['parameters']
        item=next(v for v in family['frames'] if v['time']==0.)
        C=archive.member(item['mirror_curve']);self.z=list(map(f.q,C['z']))
        self.wc=[stitch.choose_widths(C['z'],C['c'][:,:,j])[0] for j in (0,1)]
        self.zl,self.zr=self.z[0],self.z[-1];self.L=self.zr-self.zl
        S=1.10;h=.69;self.H=params['H0'];self.r=params['r']
        self.cap=yaw.receiver.Uniform(S,h,self.H,.83,rolling=self.r)
        self.stop=min(params['stop'],.5*(float(self.zr)-self.cap.O),.15*float(self.L))
        W=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(0.),
                    np.stack([archive.member(a['file'])['weights'] for a in family['anchors']]))
        self.weights=[list(map(f.q,col)) for col in W.T]
        self.knots=list(map(f.q,np.r_[np.zeros(6),[.065,.16,.29,.44,.60,.75,.89],np.ones(6)]))
        raw=yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
        self.wide=yaw.receiver.old.ports.world.Wide(raw,2)
        self.ring=cfg['shifted']['ring']
        assert self.wide.grid[0]==self.wide.t[0] and self.ring==23
        def saved(folder,key):
            return np.load(args.input/folder/cfg[folder][key]['name'])
        nat=saved('two_forms','native');tab=f.Table(nat['z_edges'],nat['lower'],nat['upper'])
        self.lower=src.jets.TrueNative(self.wide,src.bank(saved('two_forms','lower_inverse'),tab))
        self.upper=analytic.TrueCap(self.cap,None)
        self.logdelta=[I(-8.53e-12,8.53e-12),I(-7.69e-11,7.69e-11)]

    def upper_section(self,z,c,s):
        old=self.upper.points.section(z,c,s)
        v=self.upper.bundle(z,c,s,old)
        return stack([v0.b+v0.d for v0 in v])

    def widths(self,z):
        i=max(0,min(len(self.z)-2,next((j-1 for j,t in enumerate(self.z) if t>z),len(self.z)-2)))
        L=self.z[i+1]-self.z[i];x=(z-self.z[i])/L;out=[]
        # The smooth source uses the prescribed bounded log-Hermite end
        # correction on each shared-jet width. Enclose that correction and its
        # physical first derivative independently, with proven global bounds.
        ex=I(1)-I(8.54e-12,8.54e-12);ex=I(ex.l,(I(1)/ex).h)
        for w in self.wc:
            c=w[i];v=f.wrap(f.casteljau(c,x));d=f.wrap(f.casteljau([5*(b-a)/L for a,b in zip(c,c[1:])],x))
            out.append([ex*v,ex*(d+v*self.logdelta[1]),I(0.)])
        return out

    def mass(self,z):
        x=(z-self.zl)/self.L;out=[]
        for c in self.weights:
            t=self.knots
            d=[5*(b-a)/(t[j+6]-t[j+1])/self.L for j,(a,b) in enumerate(zip(c,c[1:]))]
            out.append([f.wrap(f.bspline(t,c,x)),f.wrap(f.bspline(t[1:-1],d,x,k=4))])
        return out

    def outer(self,q,cp,sp):
        n=len(cp.l);Z=array(f.wrap(q),n)
        M=self.widths(q);ww=self.mass(q)
        a,b=[v[0] for v in M];u=cp/a;v=sp/b;norm=f.length([u,v])
        nh=[u/norm,v/norm];tt=[-nh[1],nh[0]];frame=(nh,tt)
        items=[]
        for source,edge,sg in [(0,self.zl,1),(1,self.zr,-1)]:
            t,d,dd=f.step((Z-f.wrap(edge))*sg,self.stop)
            zz=f.wrap(edge)+t*sg
            read=self.lower.read if source==0 else self.upper_section
            axes=[];scale=[]
            for j in range(2):
                data=read(zz,array(I(1.-j),n),array(I(float(j)),n))
                y,p=data[...,0],data[...,1];axes.append(y)
                scale.append(world.ratio(M[j],[y,p*d,I(0.)]))
            p0=cp/axes[0];p1=sp/axes[1];mm=f.length([p0,p1]);uu=[p0/mm,p1/mm]
            data=read(zz,*uu)
            raw=[data[...,i] for i in range(6)]
            items.append(world.push(raw,frame,scale,uu,d,sg*dd))
        for j in range(3):
            items.append(world.push(f.rounded(cp,sp,j),frame,M,[cp,sp],I(0.),I(0.)))
        h=hp=p=I(0.)
        for (w,d),a in zip(ww,items):
            h=h+w*a[0];hp=hp+w*a[3];p=p+d*a[0]+w*a[1]
        inv=I(1)/(I(1)+p.sq()).sqrt()
        return stack([(h+self.r*inv)*nh[j]+hp*tt[j] for j in range(2)]+[Z-self.r*p*inv])
