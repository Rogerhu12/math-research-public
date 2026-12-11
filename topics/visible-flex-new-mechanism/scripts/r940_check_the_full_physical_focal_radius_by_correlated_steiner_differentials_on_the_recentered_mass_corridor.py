"""Enclose d/s and the two actual focal thresholds jointly on the complete measured Gauss mass corridor."""
import sys,json
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebder
from numba import njit
from flint import arb,ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass
from r940_complete_the_signed_parallel_regularity_on_every_box_of_the_continuous_three_integral_sphere import grids,signed_curv
from r940_price_the_changing_curvature_sign_region_to_bound_true_mass_roots_between_the_measured_stations import chord_error

class LocalMoments:
    def __init__(self,p,err):
        self.p=p;self.err=err;self.x=chebder(p,axis=0);self.y=chebder(p,axis=1)
        # Each Chebyshev derivative coefficient is an integer-weighted sum of original binary coefficients.
        # An absolute coefficient error <1e-6 in each gradient sum follows from the conservative l1 guard below.
        n,m=p.shape;assert max(n,m)<=100 and np.sum(abs(p))<2000
        i=np.arange(n,dtype=float);j=np.arange(m,dtype=float);P=abs(p)
        self.xx=((i*i*(i*i-1)/3)@P).sum()+1e-6;self.yy=(P@(j*j*(j*j-1)/3)).sum()+1e-6;self.xy=(i*i)@P@(j*j)+1e-6
        self.xx*=1+1e-12;self.yy*=1+1e-12;self.xy*=1+1e-12
    def linear(self,x,y,dx,dy):
        # Use the bounded trigonometric Chebyshev basis, with directed cosine lookup, for all three center values.
        # The arguments are true binary numbers; extent pads account for forming the center/scale coordinates.
        def table(z,n):
            z=max(-1.,min(1.,float(z)));a=mass.dy(z).acos();return np.array([float((k*a).cos().mid()) for k in range(n)])
        T=table(x,self.p.shape[0]);V=table(y,self.p.shape[1])
        f=T@self.p@V;gx=T[:-1]@self.x@V;gy=T@self.y@V[:-1]
        # DCT-array l1 <2000, degree ≤100, dot-product gamma(200) gives ≤2e-10 on f and <2e-6 on the differentiated arrays.
        er=self.err+0.5*self.xx*dx*dx+self.xy*dx*dy+.5*self.yy*dy*dy+1e-7+3e-6*(dx+dy)
        return float(f),np.array([gx,gy]),float(er)

def inverse_bounds(polys,x,y,dx,dy,R,ref,delta):
    M0,Mg,em=polys[1].linear(x,y,dx,dy);A0,Ag,ea=polys[0].linear(x,y,dx,dy)
    extent=np.array([dx,dy]);mrad=abs(Mg)@extent+em
    pp=4*np.pi;E=M0*M0-pp*A0;eg=2*M0*Mg-pp*Ag
    re=2*abs(M0)*em+pp*ea+mrad*mrad+3e-7
    evar=abs(eg)@extent+re+3e-7;lo=E-evar
    if lo<=0:return (-1e5,1e5,lo)
    # Linearize sqrt(E) once. This keeps cancellation with the same M in (d±r)/s.
    a=np.sqrt(E);sg=eg/(2*a);rs=re/(2*a)+evar**2/(8*lo**1.5)+3e-8
    outs=[]
    for rad in (-R,R):
        C=(ref[0]/(4*arb.pi())+mass.dy(delta)+mass.dy(rad))/ref[1].sqrt()
        co=float(C.mid());cc=float(abs(C-mass.dy(co)).upper())+1e-10
        z=co*a-M0/pp;d=co*sg-Mg/pp
        rv=abs(d)@extent+abs(co)*rs+em/pp+cc*np.sqrt(E+evar)+3e-7
        outs.append((z-rv,z+rv))
    return outs[0][0],outs[1][1],lo

@njit
def shape_cell(X,T,V,MM,i,j,n,ac,tt,bc,bt):
    x=np.empty((6,2));h=np.pi/n
    for k in range(6):
        lo=1e8;hi=-1e8
        for di in (0,1):
            for dj in (0,1):
                ii=i+di;jj=(j+dj)%(2*n)
                a=X[k,ii,jj];b=T[k,ii,jj];c=V[k,ii,jj]
                val=a+ac*b+bc*c;var=tt*abs(b)+bt*abs(c)
                lo=min(lo,val-var);hi=max(hi,val+var)
        M=MM[0,k]+max(abs(ac-tt),abs(ac+tt))*MM[1,k]+max(abs(bc-bt),abs(bc+bt))*MM[2,k]
        err=9*h*h*M+2e-9;x[k,0]=lo-err;x[k,1]=hi+err
    return signed_curv(x)

@njit
def sweep(X,T,V,M,n,z,old):
    ac,tw,bc,bw,L,H=z
    kp=1/max(1e-16,-L);kn=1/max(1e-16,H);visited=0;delta=1e9;found=[]
    total=2*n*n if len(old)==0 else 4*len(old)
    for k in range(total):
        if len(old)==0:i=k//(2*n);j=k%(2*n)
        else:
            code=old[k//4];i=2*(code//n)+(k%4)//2;j=2*(code%n)+k%2
        pp,nn,ww=shape_cell(X,T,V,M,i,j,n,ac,tw,bc,bw)
        v=min(kp-max(pp,ww),kn-nn)-1e-8
        delta=min(v,delta);visited+=1
        if v<=0:found.append(i*(2*n)+j)
    return np.array(found,dtype=np.int64),delta,visited

def main():
    ctx.prec=144;q=json.loads(Path(sys.argv[1]).read_text());rt=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda s:np.load(next(rt.rglob(s)));src=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    inp=mass.build_samples(get('analytic-reciprocal-sphere-6-0.npz')['axes'],np.vstack((src['coeff'],src['donor'])))
    z=get('global-two-moment-inverse-and-regular-parallel-boxes.npz');model=get('area-and-total-mean-polynomials-on-the-whole-positive-mass-corridor.npz')
    ref=[mass.dy(x[0]).union(mass.dy(x[1])) for x in z['reference'][1:3]];delta=float(z['delta']);R=float(q['radius'])
    st=get(q['station_member'])['stations']
    old=json.loads(next(rt.rglob('positive-mass-root-time-certificates.json')).read_text());new=json.loads(next(rt.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    certs=[(z[0],z[1],z[2],0.,0.,old['halfwidth'],-z[5]) for z in old['proved']]
    certs +=[(z[0],z[1],z[2],z[3],z[4],new['new_halfwidth'],-z[5]) for z in new['proved']]
    nc=q['chord_angular'];Ic=mass.WorldGrid.axes(None,2*nc,False,False);vc=mass.grid(inp[:,:,-1],Ic);wt=np.array([float((((arb.pi()*i/nc).cos()-(arb.pi()*(i+1)/nc).cos())*arb.pi()/nc).upper())+1e-15 for i in range(nc)])
    history=[];parameters=[];widths=[];remainder=[];obs=[];origin=0
    for j in range(16):
        X0=inp[:,:,j];T0=inp[:,:,j+1]-X0;xc=mass.grid(X0,Ic);tc=mass.grid(T0,Ic);bank=grids(xc,tc,vc,nc)
        ps=[LocalMoments(model[k+str(j)],float(model['err'+str(j)])) for k in ('A','M')];center,B=model['scalar_axis'+str(j)]
        ss=st[st[:,0]==j];boxes=[]
        for x,y in zip(ss[:-1],ss[1:]):
            a,b=x[1],y[1];c=next(k for k in certs if k[0]==j and k[1]<=a<b<=k[2])
            w,rate=c[5:];o0=c[3]+c[4]*(a-(c[1]+c[2])/2);o1=c[3]+c[4]*(b-(c[1]+c[2])/2)
            da=max(x[3],o0-w-1e-12);db=max(y[3],o1-w-1e-12);ua=min(x[4],o0+w+1e-12);ub=min(y[4],o1+w+1e-12)
            e0,c0,_=chord_error(bank,a,b,da,db,wt,True);e1,_,_=chord_error(bank,a,b,ua,ub,wt,False)
            d=(e0+c0+1e-8)/rate+1e-10;u=(e1+1e-8)/rate+1e-10;widths.append([j,a,b,da,db,ua,ub,d,u])
            for ii in range(q['time_subcells']):
                h0=ii/q['time_subcells'];h1=(ii+1)/q['time_subcells'];ca=(a+b)/2+(b-a)*((h0+h1)/2-.5);dt=(b-a)*(h1-h0)/2+2e-12
                lo=max(min((1-h)*o0+h*o1 for h in (h0,h1))-w-1e-10,min((1-h)*da+h*db for h in (h0,h1))-d)
                hi=min(max((1-h)*o0+h*o1 for h in (h0,h1))+w+1e-10,max((1-h)*ua+h*ub for h in (h0,h1))+u)
                assert lo<=hi
                ned=max(1,int(np.ceil((hi-lo)/q['max_beta'])))
                for l,h in zip(np.linspace(lo,hi,ned+1)[:-1],np.linspace(lo,hi,ned+1)[1:]):
                    cb=(l+h)/2;wd=(h-l)/2+2e-12;tl,th,el=inverse_bounds(ps,2*ca-1,(cb-center)/B,2*dt+1e-10,wd/B+1e-10,R,ref,delta)
                    boxes.append([ca,dt,cb,wd,tl,th]);parameters.append([j,ca,dt,cb,wd,tl,th,el])
        del bank,xc,tc;obs0=np.empty(len(boxes));idx=list(range(len(boxes)));active={i:np.empty(0,dtype=np.int64) for i in idx}
        for n in q['angular_levels']:
            if not idx:break
            I=mass.WorldGrid.axes(None,2*n,False,False);X=mass.grid(X0,I);T=mass.grid(T0,I);V=mass.grid(inp[:,:,-1],I)
            M=np.array([mass.bounds(f,n) for f in (X,T,V)]);pending=[];count=0;worst=1e9
            for i in idx:
                nz,val,nt=sweep(X,T,V,M,n,np.array(boxes[i]),active[i]);count+=nt;worst=min(worst,val)
                if len(nz):active[i]=nz;pending.append(i)
                else:del active[i]
                obs0[i]=val
            idx=pending;history.append([j,n,len(boxes),len(idx),sum(len(active[i]) for i in idx),count,worst])
            print('TRUE TWO-SIDED TUBE ON THE CORRELATED SCALAR CORRIDOR',history[-1],flush=True);del X,T,V
        for i in idx:
            codes=np.sort(active[i])
            starts=np.r_[0,np.flatnonzero(np.diff(codes)!=1)+1]
            ends=np.r_[starts[1:],len(codes)]
            remainder.extend((j,origin+i,int(codes[left]),int(right-left)) for left,right in zip(starts,ends))
        origin+=len(boxes);obs.extend(obs0)
        np.savez_compressed(out/'correlated-signed-parallel-radius-with-all-remaining-angular-and-time-addresses.npz',boxes=parameters,history=history,failed_code_runs=remainder,widths=widths,margin=obs,radius=R)
    print('COMPLETE CONTINUOUS RADIUS ENCLOSURE',R,'parameter boxes',len(parameters),'unresolved angular/parameter pairs',sum(ii[3] for ii in remainder),'unresolved boxes',len(set(z[1] for z in remainder)),'temporal slack',np.max(np.array(widths)[:,-2:],axis=0),'min excess',np.array(parameters)[:,-1].min(),flush=True)
if __name__=='__main__':main()
