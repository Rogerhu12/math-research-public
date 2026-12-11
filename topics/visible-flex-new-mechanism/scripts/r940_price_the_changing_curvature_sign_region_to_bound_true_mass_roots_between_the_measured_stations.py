"""Enclose the physical implicit Gauss-mass root between true stations with a signed quadratic remainder."""
from pathlib import Path
import sys,json
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass
from r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie import outward,add,sub,mul,sq,scale
from r940_complete_the_signed_parallel_regularity_on_every_box_of_the_continuous_three_integral_sphere import grids,signed_curv,reciprocal,sqrt_iv,ab
from r940_validate_both_steiner_moments_over_the_continuous_positive_mass_root_of_the_192_step_sphere import bound
@njit
def gauss_derivatives(x,v):
    U,g,h,a,b,c=x[0],x[1],x[2],x[3],x[4],x[5]
    dU,dg,dh,da,db,dc=v[0],v[1],v[2],v[3],v[4],v[5]
    q=add(sq(U),add(sq(g),sq(h)));inv=reciprocal(q);inv3=mul(inv,sqrt_iv(inv));iv5=mul(inv,inv3)
    d=sub(mul(a,c),sq(b));d1=sub(add(mul(da,c),mul(a,dc)),scale(mul(db,b),2.))
    d2=scale(sub(mul(da,dc),sq(db)),2.)
    B=mul(U,d);B1=add(mul(dU,d),mul(U,d1));B2=add(scale(mul(dU,d1),2.),mul(U,d2))
    Q1=add(mul(U,dU),add(mul(g,dg),mul(h,dh)));vn=add(sq(dU),add(sq(dg),sq(dh)))
    f=scale(mul(B,inv3),-1.);first=sub(scale(mul(mul(B,Q1),iv5),3.),mul(B1,inv3))
    second=add(scale(mul(B2,inv3),-1.),scale(mul(mul(B1,Q1),iv5),6.))
    second=add(second,scale(mul(mul(B,iv5),sub(vn,scale(mul(sq(Q1),inv),5.))),3.))
    return f,first,second

@njit
def value(x):
    q=add(sq(x[0]),add(sq(x[1]),sq(x[2])));iv=reciprocal(q)
    return scale(mul(mul(x[0],sub(mul(x[3],x[5]),sq(x[4]))),mul(iv,sqrt_iv(iv))),-1.)
@njit
def harm(a,b):
    x=max(0.,a);y=max(0.,b)
    return x*y/max(1e-38,x+y)+1e-13
@njit
def chord_error(bank,t0,t1,b0,b1,wt,lower):
    n=len(wt);total=0.;cross=0.;count=0
    x=np.zeros((6,2));v=np.empty((6,2));y0=np.empty((6,2));y1=np.empty((6,2))
    for i in range(n):
        for j in range(2*n):
            for k in range(6):
                A=bank[0,i,j,k];B=bank[1,i,j,k];V=bank[2,i,j,k]
                p=add(A,add(scale(B,t0),scale(V,b0)));q=add(A,add(scale(B,t1),scale(V,b1)))
                y0[k,0],y0[k,1]=p;y1[k,0],y1[k,1]=q
                x[k,0]=min(p[0],q[0])-1e-11;x[k,1]=max(p[1],q[1])+1e-11
                v[k,0],v[k,1]=add(mul(B,outward(t1-t0,t1-t0)),mul(V,outward(b1-b0,b1-b0)))
            if sub(mul(x[3],x[5]),sq(x[4]))[0]>0:continue
            if x[0,0]<=.06:return (1e5,1e5,-1)
            F,fp,fpp=gauss_derivatives(x,v);count+=1
            total+=wt[i]*max(0.,fpp[1] if lower else -fpp[0])/8
            if lower:
                f0=value(y0);f1=value(y1)
                if (f0[0]<0 and f1[1]>0) or (f1[0]<0 and f0[1]>0):
                    cc=max(harm(-f0[0],f1[1]),harm(-f1[0],f0[1]))
                    cross+=wt[i]*min(cc,ab(fp)/4+1e-10)
    return (total+1e-7+2*n*n*1e-15*(1+total),cross+1e-7+2*n*n*1e-15*(1+cross),count)

def audit_brackets(root,stations,target):
    old=json.loads(next(root.rglob('positive-mass-root-time-certificates.json')).read_text())
    new=json.loads(next(root.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    tubes=[(z[0],z[1],z[2],0.,0.,old['halfwidth'],-z[5]) for z in old['proved']]
    tubes.extend((z[0],z[1],z[2],z[3],z[4],new['new_halfwidth'],-z[5]) for z in new['proved'])
    windows=[]
    for row in stations:
        j,t,b,L,H,pl,pu=row[:7]
        tt=[(o+d*(t-(a+c)/2),w,k) for J,a,c,o,d,w,k in tubes if J==j and a<=t<=c]
        low=max(x-w-1e-12 for x,w,k in tt);high=min(x+w+1e-12 for x,w,k in tt)
        scores=[k for x,w,k in tt if abs(b-x)+1e-12<w]
        if scores:
            k=max(scores);low=max(low,b+min(0.,pl-target)/k-1e-8);high=min(high,b+max(0.,pu-target)/k+1e-8)
        assert low<=high;windows.append([low,high])
    arr=np.array(windows);print('INDEPENDENT TUBE MEMBERSHIP AT ALL MEASURED STATIONS',arr[[0,-1]].tolist(),float(np.max(arr[:,1]-arr[:,0])),flush=True)
    return arr

def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda n:np.load(next(root.rglob(n)));src=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    samples=mass.build_samples(get('analytic-reciprocal-sphere-6-0.npz')['axes'],np.vstack((src['coeff'],src['donor'])))
    old=json.loads(next(root.rglob('positive-mass-root-time-certificates.json')).read_text())
    new=json.loads(next(root.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    certs=[(z[0],z[1],z[2],0.,0.,old['halfwidth'],-z[5]) for z in old['proved']]
    certs +=[(z[0],z[1],z[2],z[3],z[4],new['new_halfwidth'],-z[5]) for z in new['proved']]
    edge=get('high-order-gauss-boundary-integrals-and-enclosed-physical-roots.npz');stations=edge['stations']
    stations[:,3:5]=audit_brackets(root,stations,float(src['target']));records=[];amps=[]
    n=q['angular'];I=mass.WorldGrid.axes(None,2*n,False,False);wt=np.array([float((((arb.pi()*i/n).cos()-(arb.pi()*(i+1)/n).cos())*arb.pi()/n).upper())+1e-15 for i in range(n)])
    V=mass.grid(samples[:,:,-1],I);reference=get('global-two-moment-inverse-and-regular-parallel-boxes.npz');mb=get('area-and-total-mean-polynomials-on-the-whole-positive-mass-corridor.npz')
    Mref,Eref=reference['reference'][1:3];delta=float(reference['delta'])
    for j in range(16):
        X=mass.grid(samples[:,:,j],I);T=mass.grid(samples[:,:,j+1]-samples[:,:,j],I);bank=grids(X,T,V,n)
        ss=stations[stations[:,0]==j];modA=mb['A'+str(j)];modM=mb['M'+str(j)];ca,B=mb['scalar_axis'+str(j)];er=float(mb['err'+str(j)])
        for x,y in zip(ss[:-1],ss[1:]):
            a,b=x[1],y[1];c=next(k for k in certs if k[0]==j and k[1]<=a<b<=k[2])
            w,rate=c[5:];l0=c[3]+c[4]*(a-(c[1]+c[2])/2);l1=c[3]+c[4]*(b-(c[1]+c[2])/2)
            da=max(x[3],l0-w-1e-12);db=max(y[3],l1-w-1e-12);ua=min(x[4],l0+w+1e-12);ub=min(y[4],l1+w+1e-12)
            # Below the old lower face or above its upper face the old tube already proves the one-sided root conclusion.
            assert da<=ua and db<=ub
            so,sm,nn=chord_error(bank,a,b,da,db,wt,True);su,_,nu=chord_error(bank,a,b,ua,ub,wt,False)
            # On the part inside the old tube, its actual directed slope converts value error to scalar error.
            E=(so+sm+1e-8)/rate+1e-10;F=(su+1e-8)/rate+1e-10
            records.append([j,a,b,da,db,ua,ub,so,sm,su,E,F,nn,nu])
            for kk in range(q['time_subcells']):
                h0=kk/q['time_subcells'];h1=(kk+1)/q['time_subcells'];mu=(a+b)/2+(b-a)*((h0+h1)/2-.5);tw=(b-a)*(h1-h0)/2+1e-12
                lbase=min((1-h)*l0+h*l1 for h in (h0,h1));ubase=max((1-h)*l0+h*l1 for h in (h0,h1))
                L=max(lbase-w-2e-10,min((1-h)*da+h*db for h in (h0,h1))-E)
                H=min(ubase+w+2e-10,max((1-h)*ua+h*ub for h in (h0,h1))+F)
                assert L<=H and abs((L+H)/2-ca)+(H-L)/2<B+1e-10
                mid=(L+H)/2;hw=(H-L)/2+1e-11;A,M=[bound(f,er,mu,mid-ca,tw,hw,B) for f in (modA,modM)]
                e0=M[0]**2-4*np.pi*A[1]-1e-7;e1=M[1]**2-4*np.pi*A[0]+1e-7
                if e0>0:sl=np.sqrt(Eref[0]/e1)-1e-8;sh=np.sqrt(Eref[1]/e0)+1e-8;dl=(Mref[0]-sh*M[1])/(4*np.pi)+delta-1e-7;dh=(Mref[1]-sl*M[0])/(4*np.pi)+delta+1e-7
                else:sl=0.;sh=1e5;dl=-1e5;dh=1e5
                amps.append([j,mu-tw,mu+tw,L,H,e0,e1,sl,sh,dl,dh])
        np.savez_compressed(out/'quadratic-time-controls-on-the-cut-gauss-mass-root-and-physical-steiner-parameters.npz',chords=records,boxes=amps)
        z=np.array(amps);z=z[z[:,0]==j];print('COMPLETE RECIPROCAL SPHERE CORRIDOR',j,len(z),np.max(z[:,4]-z[:,3]),np.max(z[:,8]-z[:,7]),np.max(z[:,10]-z[:,9]),flush=True)
    z=np.array(amps);r=np.array(records);print('WHOLE QUADRATIC SIGN-CROSSING CORRIDOR',len(r),len(z),'max root width',max(z[:,4]-z[:,3]),'lower smooth and sign-crossing, upper smooth',np.max(r[:,7:10],axis=0),'maximum new correction slack',np.max(r[:,10:12],axis=0),'min excess',min(z[:,5]),flush=True)
if __name__=='__main__':main()
