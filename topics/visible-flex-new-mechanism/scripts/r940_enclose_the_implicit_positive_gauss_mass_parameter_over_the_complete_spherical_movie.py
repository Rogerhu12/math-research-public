"""Directed existence boxes for a common positive Gauss mass, using its negative-curvature complement."""
import sys,json
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
from r940_enclose_both_integrals_and_the_scale_and_offset_over_every_time_of_the_analytic_spheres import WorldGrid,sm,dy,dot,legendre

@njit
def outward(a,b):
    return (a-2e-14*(1+abs(a)),b+2e-14*(1+abs(b)))
@njit
def add(a,b):return outward(a[0]+b[0],a[1]+b[1])
@njit
def sub(a,b):return outward(a[0]-b[1],a[1]-b[0])
@njit
def mul(a,b):
    x=a[0]*b[0];y=a[0]*b[1];z=a[1]*b[0];w=a[1]*b[1]
    return outward(min(x,y,z,w),max(x,y,z,w))
@njit
def sq(a):
    return outward(max(0.,a[0],-a[1])**2,max(-a[0],a[1])**2)
@njit
def scale(a,b):return mul(a,(b,b))
@njit
def det(x):
    return sub(mul(x[3],x[5]),sq(x[4]))
@njit
def gauss_der(x,v,d):
    w2=add(add(sq(x[0]),sq(x[1])),sq(x[2]))
    assert x[0,0]>.09 and w2[0]>.008
    w3=outward(w2[1]**-1.5,w2[0]**-1.5);w5=outward(w2[1]**-2.5,w2[0]**-2.5)
    dd=sub(add(mul(x[3],v[5]),mul(x[5],v[3])),scale(mul(x[4],v[4]),2.))
    uvd=add(add(mul(x[0],v[0]),mul(x[1],v[1])),mul(x[2],v[2]))
    value=sub(mul(add(mul(v[0],d),mul(x[0],dd)),w3),scale(mul(mul(mul(x[0],d),uvd),w5),3.))
    if d[1]>=0:return (min(value[0],0.),max(value[1],0.))
    return value

def build_samples(axes,coeff):
    out=np.zeros((16,16,len(coeff),6));cs=[[dy(v) for v in row] for row in coeff.T]
    deg=[j for j in range(7) for _ in range(2*j+1)];axes=[[dy(x) for x in row] for row in axes]
    for j in range(16):
        a=arb.pi()*j/8;st,ct=a.sin(),a.cos()
        for k in range(16):
            b=arb.pi()*k/8;sf,cf=b.sin(),b.cos()
            n=(st*cf,st*sf,ct);E=(ct*cf,ct*sf,-st);F=(-sf,cf,arb(0));sums=[[arb(0) for _ in range(6)] for _ in coeff]
            for axis,ell,ww in zip(axes,deg,cs):
                z=dot(n,axis);f,d,dd=legendre(ell,z);x,y=dot(E,axis),dot(F,axis);h=f-d*z
                fields=(f,d*x,d*y,h+dd*x*x,dd*x*y,h+dd*y*y)
                for a,w in zip(sums,ww):
                    for l in range(6):a[l]+=w*fields[l]
            for l,row in enumerate(sums):out[j,k,l]=[sm(v) for v in row]
    assert np.max(abs(out))<4
    return out

def grid(samples,interp):
    z=np.einsum('qi,ijv->qjv',interp,samples)
    out=np.einsum('pj,qjv->vqp',interp,z,optimize=True)
    assert np.max(abs(out))<4
    return np.ascontiguousarray(out)
def bounds(x,n):
    h=np.pi/n;mx=np.max(abs(x),axis=(1,2))+2e-10
    # Any torus point is within half a grid step in each coordinate.
    return mx/(1-6*h)+2e-9

@njit
def cell(X,i,j,M,h,derivatives):
    n=X.shape[1];raw=np.empty((6,4));box=np.empty((6,2));D1=np.zeros(6);D2=np.zeros(6)
    for k in range(6):
        for a in range(2):
            for b in range(2):
                ii=(i+a)%n;jj=(j+b)%n;f=X[k,ii,jj];raw[k,2*a+b]=f
                if derivatives:
                    d=max(abs(X[k,(ii+1)%n,jj]-2*f+X[k,(ii-1)%n,jj]),abs(X[k,ii,(jj+1)%n]-2*f+X[k,ii,(jj-1)%n]))/h**2
                    D2[k]=max(D2[k],d)
        if derivatives:
            D2[k]+=1296*M[k]*h**2/12+216*M[k]*h+8e-10/h**2+1e-8
            D2[k]=min(D2[k],36*M[k]+1e-8)
            # Interpolate the endpoint difference along the transverse coordinate, using the mixed derivative bound.
            slopes=max(abs(raw[k,1]-raw[k,0]),abs(raw[k,3]-raw[k,2]),abs(raw[k,2]-raw[k,0]),abs(raw[k,3]-raw[k,1]))/h
            D1[k]=min(6*M[k]+1e-8,slopes+(D2[k]+36*M[k])*h+3e-10/h)
            er=D2[k]*h**2/4+1e-10
        else:er=36*M[k]*h**2/4+1e-10
        box[k,0]=np.min(raw[k])-er;box[k,1]=np.max(raw[k])+er
    return raw,box,D1,D2

@njit
def mass_center(X,M,h,wl,wr):
    # Only cells that can actually meet K<=0 contribute, since total signed curvature is exactly 4*pi.
    n=len(wl);lo=0.;hi=0.;neg=0;amb=0
    for i in range(n):
        for j in range(2*n):
            raw,x,D1,D2=cell(X,i,j,M,h,True);dt=det(x)
            if dt[0]>0:continue
            neg+=1;amb+=int(dt[1]>=0);absx=np.maximum(-x[:,0],x[:,1]);u,g,y,a,b,c=absx
            w=np.sqrt(np.sum(np.maximum(0.,np.maximum(x[:3,0],-x[:3,1]))**2))
            assert w>.085 and x[0,0]>.085
            du,dg,dy,da,db,dc=D1;uu,gg,yy,aa,bb,cc=D2
            df=max(abs(dt[0]),abs(dt[1]));dv=da*c+a*dc+2*b*db
            d2=aa*c+a*cc+2*b*bb+2*da*dc+2*db*db
            H=u*df;H1=du*df+u*dv;H2=uu*df+2*du*dv+u*d2
            w1=np.sqrt(du*du+dg*dg+dy*dy);w22=np.sqrt(uu*uu+gg*gg+yy*yy)
            f2=H2/w**3+6*H1*w1/w**4+3*H*w22/w**4+15*H*w1*w1/w**5
            corner_error=2e-10*((df+u*(a+c+2*b))/w**3+3*H*np.sqrt(3.)/w**4)
            er=(f2*h*h/4+corner_error)*(1+1e-10)+2e-7
            u0=raw[0];xx=raw[1];yy0=raw[2];ff=-u0*(raw[3]*raw[5]-raw[4]**2)/(u0*u0+xx*xx+yy0*yy0)**1.5
            mean=wl[i]*(ff[0]+ff[1])+wr[i]*(ff[2]+ff[3])
            pp=np.maximum(ff,0.);pos=wl[i]*(pp[0]+pp[1])+wr[i]*(pp[2]+pp[3]);area=2*(wl[i]+wr[i])
            lo+=max(0.,mean-area*er);hi+=min(pos+area*er,area*max(0.,np.max(ff)+er))
    roundoff=(1+abs(lo)+abs(hi))*(2*n*n*8e-16+2e-13)+3e-7
    return 4*np.pi+lo-roundoff,4*np.pi+hi+roundoff,neg,amb

@njit
def slope_bounds(X,T,V,M,MT,MV,h,wl,wr,twidth,bmid,bwidth):
    n=len(wl);low=0.;high=0.;tl=0.;tu=0.;absolute=0.
    for i in range(n):
        area=2*(wl[i]+wr[i])
        for j in range(2*n):
            _,x,_,_=cell(X,i,j,M,h,False);_,t,_,_=cell(T,i,j,MT,h,False);_,v,_,_=cell(V,i,j,MV,h,False)
            for k in range(6):
                a=add(add(x[k],mul(t[k],(-twidth,twidth))),mul(v[k],(bmid-bwidth-1e-12,bmid+bwidth+1e-12)))
                x[k,0],x[k,1]=a
            d=det(x)
            if d[0]>0:continue
            bb=gauss_der(x,v,d);tt=gauss_der(x,t,d)
            low-=area*bb[1];high-=area*bb[0];tl-=area*tt[1];tu-=area*tt[0]
            absolute+=area*max(abs(bb[0]),abs(bb[1]),abs(tt[0]),abs(tt[1]))
    # Polar area weights have per-weight center error well below 2e-15*h, all local densities checked by broad output price below.
    roundoff=(1+absolute)*(2*n*n*8e-16+2e-13)+3e-7
    return low-roundoff,high+roundoff,tl-roundoff,tu+roundoff

def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    src=np.load(next(root.rglob(q['member'])));data=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')))
    samples=build_samples(data['axes'],np.vstack((src['coeff'],src['donor'])));n=q['angular'];h=np.pi/n
    interp=WorldGrid.axes(None,2*n,False,False);V=grid(samples[:,:,-1],interp);MV=bounds(V,n)
    wl=[];wr=[]
    for i in range(n):
        a=arb.pi()*i/n;b=arb.pi()*(i+1)/n;ss=(b.sin()-a.sin())/(b-a);dl=arb.pi()/(2*n)
        for row,vv in ((wl,dl*(a.cos()-ss)),(wr,dl*(ss-b.cos()))):
            z=sm(vv);assert abs(vv-dy(z))<arb('3e-16')*vv;row.append(z)
    wl=np.array(wl);wr=np.array(wr);assert min(wl)>0 and min(wr)>0
    target=float(src['target']);B=q['halfwidth'];result=[];unpaid=[]
    X=grid(samples[:,:,0],interp)
    for j in range(len(src['coeff'])-1):
        Y=grid(samples[:,:,j+1],interp);T=Y-X;MT=bounds(T,n);stack=[(0.,1.,0)]
        while stack:
            a,b,depth=stack.pop();mu=(a+b)/2;tw=(b-a)/2;xx=X+mu*T;M=bounds(xx,n)
            pl,pu,neg,amb=mass_center(xx,M,h,wl,wr)
            vals=[slope_bounds(xx,T,V,M,MT,MV,h,wl,wr,tw,bc,B/q['beta_boxes']) for bc in np.linspace(-B,B,2*q['beta_boxes']+1)[1::2]]
            slope=max(z[1] for z in vals);tl=min(z[2] for z in vals);tu=max(z[3] for z in vals)
            assert max(abs(z) for row in vals for z in row)<2000
            dist=max(pu-target,target-pl)+tw*max(abs(tl),abs(tu))+1e-7
            margin=B*(-slope)-dist
            if q.get('direct_bracket',False):
                left=xx-B*V;right=xx+B*V
                # These are two different physical surfaces. Price both true integrals directly.
                llo,_,_,_=mass_center(left,bounds(left,n),h,wl,wr)
                _,rhi,_,_=mass_center(right,bounds(right,n),h,wl,wr)
                terr=tw*max(abs(tl),abs(tu))+2e-7
                margin=max(margin,min(llo-target,target-rhi)-terr)
            rec=[j,a,b,pl,pu,slope,tl,tu,dist,margin,neg,amb]
            if slope<0 and margin>2e-7:result.append(rec)
            elif depth==q['depth']:unpaid.append(rec)
            else:stack.extend([(a,mu,depth+1),(mu,b,depth+1)])
        print('IMPLICIT CERTIFICATE SEGMENT',j,'paid',len(result),'open',len(unpaid),'last', (unpaid or result)[-1][:10],flush=True);X=Y
        (out/'positive-mass-root-time-certificates.json').write_text(json.dumps(dict(target=target,halfwidth=B,proved=result,open=unpaid)))
    print('ALL TIME PHYSICAL MASS BRACKETS',len(result),len(unpaid),flush=True)
if __name__=='__main__':main()
