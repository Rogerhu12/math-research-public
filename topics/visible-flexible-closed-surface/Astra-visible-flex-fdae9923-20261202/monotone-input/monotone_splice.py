"""Replace the incorrect outer shoulder by a true-cuff Cartesian continuation on the closed shell."""
import argparse
import numpy as np
from scipy.interpolate import BSpline,make_interp_spline,CubicSpline
from monotone_closed import PARS,physical_spline,profile,shell_row,J
from monotone_fixed import FixedChart,Grid,gate,basis,EXPECTED,digest
from monotone_refine import raise_space
from monotone_metric_jets import metric_jet,jets
from monotone_shots import Shot,rotation


def blend(y,a,b):
    t=np.clip((y-a)/(b-a),0,1)
    return (t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2/(b-a),
            60*t*(1-t)*(1-2*t)/(b-a)**2)


def target(chart,y,contact):
    E,Ep,a,ap,app=metric_jet(chart,y)
    if not contact or y<=.44 or y>=.56:
        return E,Ep,a,ap,app
    wi,dwi,_=blend(y,.44,.47)
    wo,dwo,_=blend(y,.53,.56)
    w=wi*(1-wo)
    dw=dwi*(1-wo)-wi*dwo
    phi,ell,phip,ellp=jets(y)
    zp=ell*np.cos(phi)
    zpp=ellp*np.cos(phi)-ell*np.sin(phi)*phip
    new=ap**2+zp**2
    newp=2*ap*app+2*zp*zpp
    return (1-w)*E+w*new,(1-w)*Ep+w*newp+dw*(new-E),a,ap,app


class Metric:
    def __init__(self,base,n,contact):
        self.base=base
        self.contact=contact
        yy=np.arange(n+1)/n
        vals=np.array([target(base,y,contact) for y in yy])
        self.spline=CubicSpline(yy,vals)
        s=vals[:,3]/np.sqrt(vals[:,0])
        print('metric variant',contact,'axial speed sampled max',s.max(),yy[s.argmax()],flush=True)

    def __call__(self,y):
        E,Ep,a,ap,app=self.spline(y)
        sl=np.sqrt(E)
        return sl,Ep/(2*sl),a,ap/sl,a*(app/E-ap*Ep/(2*E*E))


def material(chart,y,u,window):
    # Exact same registered angular material chart as the complete Cartesian fit,
    # evaluated with the common 768-mode trapezoidal reference.
    r,z=chart.rz(y)
    data=shell_row(chart.sp,PARS,.0006,y,chart.u,r,z,chart.win)
    speed=np.linalg.norm(data[2],axis=1)
    a=speed.mean()
    h=np.fft.rfft(speed)/chart.n
    h[0]=0
    h[1:]/=1j*chart.k[1:]
    v=np.exp(1j*u[:,None]*chart.k)
    v[:,1:-1]*=2
    h0=2*np.sum(h[1:-1]).real+h[-1].real
    return u+gate(y)[0]*((v@h).real-h0)/a


def fw_values(x,theta):
    # Fourier reconstruction of a vector in a frame rotating at its material argument.
    m=len(x)
    f=np.fft.rfft(x,axis=0)/m
    waves=np.exp(3j*theta[:,None]*np.arange(len(f)))
    waves[:,1:-1]*=2
    return (waves@f).real


class Patch:
    def __init__(self,metric,side,radial,ctrl,modes,spans=256,rate=8192):
        n,cut=(384,150) if side=='inner' else (192,48)
        shot=Shot(metric,n,cut,side)
        bound=.484375 if side=='inner' else .734375
        begin=0. if side=='inner' else 1.
        sg=1 if side=='inner' else -1
        u=2*np.pi*np.arange(192)/(3*192)
        chart=metric.base
        W=chart.window(u)
        ang=basis(u,modes)[0]
        z=shot.ini.copy()
        tags=[]
        rows=[]
        maxdiff=0.
        for i in range(int(round(abs(bound-begin)*rate))+1):
            y=begin+sg*i/rate
            if i%(rate//spans)==0:
                v=material(chart,y,u,W)
                xs=rotation(fw_values(z[:,2:5],v),v-u)
                rr,zz=chart.rz(y)
                old=shell_row(chart.sp,PARS,.0006,y,u,rr,zz,W)[0]+ang@(radial(y)[3:-3]@ctrl)
                d=xs-old
                if i==0:
                    print('cartesian cuff snap',side,np.max(abs(d)),flush=True)
                    d[:]=0
                # Enforce exact mirror parity and threefold symmetry of the initial equations.
                f=np.fft.rfft(d,axis=0)/len(d)
                f[:,[0,2]]=f[:,[0,2]].real
                f[:,1]=1j*f[:,1].imag
                f=f[:49]
                tags.append(y)
                rows.append(f)
                maxdiff=max(maxdiff,np.linalg.norm(d,axis=1).max())
            if i<round(abs(bound-begin)*rate):
                h=sg/rate
                a=shot.rhs(y,z)
                b=shot.rhs(y+h/2,z+h*a/2)
                c=shot.rhs(y+h/2,z+h*b/2)
                d=shot.rhs(y+h,z+h*c)
                z+=h/6*(a+2*b+2*c+d)
        assert np.isfinite(rows).all()
        if side=='outer':
            tags=tags[::-1]
            rows=rows[::-1]
        rows=np.stack(rows)
        zero=np.zeros(rows.shape[1:],dtype=complex)
        # Both endpoint two-jets at the physical cylinder vanish exactly. At the other
        # end a cutoff of order three kills the arbitrary spline boundary derivatives.
        bc=([(1,zero),(2,zero)],[(1,zero),(2,zero)])
        self.sp=make_interp_spline(tags,rows,k=5,bc_type=bc)
        if side=='inner':
            self.sp.c[:3]=0
        else:
            self.sp.c[-3:]=0
        self.left,self.right=tags[0],tags[-1]
        self.side=side
        print('Cartesian difference',side,'band endpoints',self.left,self.right,'max sampled point distance',maxdiff,
              'last Cauchy y Gram K absC',bound,shot.audit(bound,z)[:3],flush=True)

    def jets(self,y,u,transition):
        if not self.left<=y<=self.right:
            return None
        w,wp,wpp=blend(y,*transition)
        if self.side=='inner':
            w,wp,wpp=1-w,-wp,-wpp
        if w==wp==wpp==0:
            return None
        f,g,h=[self.sp(y,nu=j) for j in range(3)]
        coeff=[w*f,wp*f+w*g,wpp*f+2*wp*g+w*h]
        freq=3j*np.arange(len(f))
        wave=np.exp(u[:,None]*freq)
        wave[:,1:]*=2
        def val(rad,ang):
            return (wave@(coeff[rad]*(freq**ang)[:,None])).real
        x,xy,xyy=val(0,0),val(1,0),val(2,0)
        ju=val(0,1)
        return x,xy,ju+J(x),xyy,val(1,1)+J(xy),val(0,2)+2*J(ju)+J(J(x))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True)
    p.add_argument('--contact',type=int,default=0)
    p.add_argument('--metric-rows',type=int,default=2048)
    args=p.parse_args()
    raw=np.load(args.start)
    spans=len(np.unique(raw['knots']))-1
    modes=int(raw['modes'])
    sp,_=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    chart=FixedChart(sp,768)
    metric=Metric(chart,args.metric_rows,args.contact)
    rad,ctrl=raise_space(args.start,spans,modes)
    inner=Patch(metric,'inner',rad,ctrl,modes)
    outer=Patch(metric,'outer',rad,ctrl,modes)
    grids=[Grid(chart,rad,spans,modes,*r) for r in [(89,47,.41,.23),(157,71,.317,.731),(173,83,.693,.389)]]
    for g in grids:
        if args.contact:
            g.data=[(v[0],target(chart,y,True)[0],*v[2:]) for y,v in zip(g.y,g.data)]
    original=[g.data for g in grids]
    for ti in [(0.14,.39),(.26,.48)]:
        for to in [(.735,.82),(.735,.88),(.75,.93),(.76,.98)]:
            peak=0.
            cur=0.
            innerpeak=0.
            outerpeak=0.
            wh=None
            for g,base in zip(grids,original):
                values=[]
                for y,of in zip(g.y,base):
                    pos=of[0]
                    for patch,trans in ((inner,ti),(outer,to)):
                        d=patch.jets(y,g.u,trans)
                        if d is not None:
                            pos=tuple(a+b for a,b in zip(pos,d))
                    values.append((pos,*of[1:]))
                g.data=values
                out=g.evaluate(ctrl)
                if out[0][0]>peak:
                    peak=out[0][0]
                    wh=out[0][1:]
                cur=max(cur,out[3])
                local=out[5].reshape(len(g.y),len(g.u))
                innerpeak=max(innerpeak,local[g.y<=ti[0]].max())
                outerpeak=max(outerpeak,local[g.y>=to[1]].max())
            print('complete splice contact, windows, peak/where, curvature, true inner/outer bands',
                  args.contact,ti,to,peak,wh,cur,innerpeak,outerpeak,flush=True)


if __name__=='__main__':
    main()
