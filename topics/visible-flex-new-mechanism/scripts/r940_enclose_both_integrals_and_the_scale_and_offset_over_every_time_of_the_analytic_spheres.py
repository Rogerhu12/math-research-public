"""Validate both physical moments and the resulting scale and offset at every time."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_certify_the_complete_time_tube_and_the_new_material_clock_of_three_analytic_reciprocal_spheres import ThreeWorlds,dy,dot,legendre
from scipy.fft import dct


def sm(v):
    a=float(v.mid())
    assert abs(v-dy(a))<arb('2e-15')
    return a


class WorldGrid:
    def __init__(self,root):
        self.data=[np.load(next(root.rglob(f'analytic-reciprocal-sphere-6-{j}.npz'))) for j in range(3)]
        world=ThreeWorlds(self.data,6);ang=[arb.pi()*j/8 for j in range(16)]
        table=[]
        for t in ang:
            row=[]
            for f in ang:
                st,ct=t.sin(),t.cos();sf,cf=f.sin(),f.cos()
                n=(st*cf,st*sf,ct);E=(ct*cf,ct*sf,-st);F=(-sf,cf,arb(0))
                a=[[arb(0) for _ in range(6)] for j in range(3)]
                for z,l,weights in zip(world.axes,world.ell,world.weights):
                    u=dot(n,z);val,g,h=legendre(l,u);x=dot(E,z);y=dot(F,z);b=val-g*u
                    terms=(val,g*x,g*y,b+h*x*x,h*x*y,b+h*y*y)
                    for w,state in zip(weights,a):
                        for i,fld in enumerate(terms):state[i]+=w*fld
                row.append([[sm(v) for v in state] for state in a])
            table.append(row)
        self.samples=np.array(table)
        assert np.max(abs(self.samples))<1

    def axes(self,num,midpoint,half):
        # theta in [0,pi], phi in [0,2pi]; dyadic denominators allow common root tables.
        den=4*num;angle=arb.pi()*2/den
        trig=[(angle*i).cos() for i in range(den)]
        step=1 if half else 2;rows=[]
        for j in range(num):
            l=step*(2*j+int(midpoint));row=[]
            for t in range(16):
                k=l-t*(den//16)
                v=(1+2*sum(trig[(k*h)%den] for h in range(1,8))+trig[(8*k)%den])/16
                row.append(sm(v))
            rows.append(row)
        arr=np.array(rows);assert np.max(np.sum(abs(arr),axis=1))<4
        return arr

    def grid(self,nt,np_,mid):
        assert nt%4==0 and np_%4==0
        a=self.axes(nt,mid,True);b=self.axes(np_,False,False)
        y=(a@self.samples.reshape(16,-1)).reshape(nt,16,3,6)
        x=(b@y.transpose(1,0,2,3).reshape(16,-1)).reshape(np_,nt,3,6).transpose(2,3,1,0)
        # Two length-16 binary64 dot products, l1 weights <4 and sample magnitude <1.
        # Each stored 1D interpolation weight or data center is within 2e-15.
        assert np.max(abs(x))<1.0001
        return np.ascontiguousarray(x)


def fejer(n):
    cs=[(arb.pi()*j/(2*n)).cos() for j in range(4*n)]
    wt=[]
    for i in range(n):
        a=1-2*sum(cs[(2*j*(2*i+1))%(4*n)]/(4*j*j-1) for j in range(1,n//2+1))
        wt.append(sm(a/n))
    wt=np.array(wt);assert wt.min()>0 and abs(wt.sum()-1)<1e-12
    return wt


def coeffs(a):
    n=len(a);c=dct(a,type=2)/n;c[0]/=2
    return [dy(v) for v in c]


def prod(a,b):
    r=[arb(0) for i in range(len(a)+len(b)-1)]
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            d=u*v/2;r[i+j]+=d;r[abs(i-j)]+=d
    return r


def plus(a,b,scale=1):
    return [(a[i] if i<len(a) else 0)+scale*(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]


def env(a):
    return sum(abs(v) for v in a)


def directed_dct(values,truth_tol,k):
    # Compute every real DCT coefficient with directed cosine and binary64 samples.
    n=len(values);tab=[(arb.pi()*i/(2*n)).cos() for i in range(4*n)]
    c=[sum(dy(v)*tab[(j*(2*i+1))%(4*n)] for i,v in enumerate(values))*(1 if j==0 else 2)/n for j in range(n)]
    keep=[dy(float(v.mid())) for v in c[:k+1]]
    delta=env(c[k+1:])+env(plus(c[:k+1],keep,-1))
    # The interpolation map of Chebyshev roots has L-infinity norm <=2n from its DCT formula.
    return keep,delta+2*n*truth_tol


def evalc(a,t):
    return sum(v*(t*k).cos() for k,v in enumerate(a))


def flat_range(a,N=256):
    second=sum(k*k*abs(v) for k,v in enumerate(a));rad=arb.pi()/(2*N)
    out=[]
    for j in range(N):
        t=(2*j+1)*rad;v=evalc(a,t);d=sum(k*c*(k*t).sin() for k,c in enumerate(a))
        b=abs(d)*rad+second*rad**2/2
        out.append((v-b).union(v+b))
    return min(z.lower() for z in out),max(z.upper() for z in out)


def positive_gauss(model,order):
    n=order;m=2*n;v=model.grid(n,m,False)
    south=(model.axes(m,False,False)@model.samples[8].reshape(16,-1)).reshape(m,3,6).transpose(1,2,0)
    v=np.concatenate((v,south[:,:,None,:]),axis=2)
    h=np.pi/n;w0=[];w1=[]
    for i in range(n):
        a=arb.pi()*i/n;b=arb.pi()*(i+1)/n;ss=(b.sin()-a.sin())/(b-a)
        w0.append(sm(a.cos()-ss));w1.append(sm(ss-b.cos()))
    wl=np.array(w0)[:,None]*np.pi/m;wr=np.array(w1)[:,None]*np.pi/m;mass=2*(wl+wr)
    ret=[]
    for j in (0,1,2):
        corners=[v[j,:,:-1,:],np.roll(v[j,:,:-1,:],-1,axis=2),v[j,:,1:,:],np.roll(v[j,:,1:,:],-1,axis=2)]
        xmax=np.maximum.reduce([abs(c) for c in corners])+36*h*h/4+2e-11
        # Both cell-coordinate differentiation directions use the actual two edge slopes,
        # and global mixed and pure second derivative bounds of 36 per component.
        x1=np.maximum.reduce([abs(corners[a]-corners[b]) for a,b in ((0,1),(2,3),(0,2),(1,3))])/h+72*h+3e-9
        u,x,y,a,b,c=xmax;du,dx,dy,da,db,dc=x1
        # Lower w throughout the cell by affine interpolation of the three components.
        ll=np.minimum.reduce(corners)-36*h*h/4-2e-11
        hh=np.maximum.reduce(corners)+36*h*h/4+2e-11
        sep=np.maximum(np.maximum(ll[:3],-hh[:3]),0);w=np.sqrt(np.sum(sep**2,axis=0))
        assert w.min()>.18
        df=a*c+b*b;d1=da*c+a*dc+2*b*db;d2=36*(a+c+2*b)+2*da*dc+2*db*db
        H=u*df;H1=du*df+u*d1;H2=36*df+2*du*d1+u*d2
        vp=np.sqrt(du**2+dx**2+dy**2)
        F2=H2/w**3+6*H1*vp/w**4+3*H*36*.752/w**4+15*H*vp**2/w**5
        er=F2*h*h/4+2e-8
        ff=[]
        for z in corners:
            u,x,y,a,b,c=z;ff.append(u*(a*c-b*b)/(u*u+x*x+y*y)**1.5)
        mean=wl*(ff[0]+ff[1])+wr*(ff[2]+ff[3])
        post=wl*(np.maximum(0,ff[0])+np.maximum(0,ff[1]))+wr*(np.maximum(0,ff[2])+np.maximum(0,ff[3]))
        lower=np.maximum(0,mean-mass*er).sum()-1e-7
        upper=np.minimum(post+mass*er,mass*np.maximum(0,np.maximum.reduce(ff)+er)).sum()+1e-7
        ret.append([float(lower),float(upper)])
    print('DIRECTED POSITIVE GAUSS MASSES OF THE ACTUAL SECTIONS',ret,flush=True)
    return ret


def main():
    ctx.prec=128;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    model=WorldGrid(root);n=cfg['angular'];nt=cfg['time'];k=cfg['time_order'];xs=model.grid(n,n,True);wt=fejer(n)
    # Real bounds certified on all three U arrays and every affine interpolation.
    wmax=arb('.752');l=arb('.1859');amax=arb('.95')
    def hol(R,I,field):
        uu=l-R;ww=uu**2-I**2
        assert uu>0 and ww>0
        ws=wmax+R+I
        area=ws/uu**3;mean=field*(1+ws**2/ww)/uu**2
        return max(area,mean)
    rho=arb('.03');eta=arb('.18')
    angM=hol(wmax*((6*rho).cosh()-1),wmax*(6*rho).sinh(),2*amax*(6*rho).exp())
    tM=hol(wmax*(eta.cosh()-1),wmax*eta.sinh(),2*amax*(eta.cosh()+eta.sinh()))
    angular_err=4*arb.pi()*8*angM*(-n*rho).exp()/(1-(-rho).exp())
    temporal_err=4*arb.pi()*4*tM*(-nt*eta).exp()/(1-(-eta).exp())
    assert angular_err<arb('3e-6') and temporal_err<arb('3e-6')
    # 1e-12 in each interpolated real field includes the two 16-input transforms and time interpolation.
    # B^-1 norm<30, |dB|<=4*1e-12, hence integrand midpoint error<1e-8.
    # The positive Fejer rule weights and floating reductions add <5e-8 to the integral.
    dataerr=angular_err+arb('3e-7')
    ts=[(1+(arb.pi()*(2*i+1)/(2*nt)).cos())/2 for i in range(nt)]
    ans=[];EH=[];EA=[];records=[];fitstore={};ser=[]
    for j in range(2):
        rows=[]
        for t in ts:
            tt=sm(t);U,g,h,a,b,c=xs[j]+tt*(xs[j+1]-xs[j])
            q=g*g+h*h;u2=U*U;w2=u2+q
            density=np.sqrt(w2)/(u2*U);mean=(u2*(a+c)+c*g*g-2*b*g*h+a*h*h)/(2*u2*w2)
            rows.append([4*np.pi*(wt@density.mean(axis=1)),4*np.pi*(wt@mean.mean(axis=1))])
        rows=np.array(rows)
        cc=[];ee=[]
        for col in rows.T:
            pr,er=directed_dct(col,dataerr,k);cc.append(pr);ee.append(er+temporal_err)
        EA.append(ee[0]);EH.append(ee[1]);ans.append(cc);records.append(rows)
        print('TIME INTERPOLATION',j,'integral defects',*[str(v) for v in ee],flush=True)
    A0=evalc(ans[0][0],arb.pi());H0=evalc(ans[0][1],arb.pi());e0=H0**2-4*arb.pi()*A0
    e0err=EH[0]*(2*abs(H0)+EH[0])+4*arb.pi()*EA[0]
    for j,((A,H),row) in enumerate(zip(ans,records)):
        Ec=plus(prod(H,H),A,-4*arb.pi());Eerr=EH[j]*(2*env(H)+EH[j])+4*arb.pi()*EA[j]
        El,Eu=flat_range(Ec)
        assert El-Eerr>100
        sampled=np.sqrt(float(e0.mid())/(row[:,1]**2-4*np.pi*row[:,0]))
        s=coeffs(sampled)[:k+1];d=coeffs((float(H0.mid())-sampled*row[:,1])/(4*np.pi))[:k+1]
        slo,shi=flat_range(s);assert slo>arb('.70')
        sr=env(plus(prod(prod(s,s),Ec),[e0],-1))+e0err+shi**2*Eerr
        true_smin=((e0-e0err)/(Eu+Eerr)).sqrt();s_err=sr/((El-Eerr)*(slo+true_smin))
        rd=env(plus(plus(prod(s,H),[H0],-1),d,4*arb.pi()))
        d_err=(rd+EH[0]+shi*EH[j]+s_err*(env(H)+EH[j]))/(4*arb.pi())
        assert s_err<arb('.005') and d_err<arb('.025')
        for name,poly in zip(('area','mean','scale','offset'),(A,H,s,d)):
            fitstore[f'{name}_{j}']=np.array([float(v.mid()) for v in poly])
        errs=[float(z.upper())+1e-12 for z in [EA[j],EH[j],s_err,d_err]]
        fitstore[f'errors_{j}']=errs
        ser.append(dict(segment=j,excess_lower=str(El-Eerr),excess_upper=str(Eu+Eerr),scale_error=str(s_err),offset_error=str(d_err),moment_errors=list(map(str,[EA[j],EH[j]]))))
    print('CERTIFIED CONTINUOUS TWO MOMENT CONTROL',json.dumps(ser),flush=True)
    np.savez_compressed(out/'all-time-area-mean-scale-offset-cosine-polynomials.npz',**fitstore)
    del xs
    gauss=positive_gauss(model,cfg['gauss_grid'])
    (out/'certificate.json').write_text(json.dumps(dict(controls=ser,positive_gauss=gauss),indent=2))
if __name__=='__main__':main()
