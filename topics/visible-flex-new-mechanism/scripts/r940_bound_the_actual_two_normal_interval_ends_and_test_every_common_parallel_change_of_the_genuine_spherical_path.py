"""Recover a continuous normal interval from only the unresolved addresses; test common parallel changes at true focal witnesses."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
from numpy.polynomial.chebyshev import chebval2d
import r940_check_the_full_physical_focal_radius_by_correlated_steiner_differentials_on_the_recentered_mass_corridor as parent
mass=parent.mass

@njit
def deficit(X,T,V,M,n,par,cut,ss,R):
    result=np.full(2,R);j,ac,dt,bc,bt,L,H,E=par
    for row in cut:
        for code in range(row[2],row[2]+row[3]):
            i=code//(2*n);k=code%(2*n);p,m,w=parent.shape_cell(X,T,V,M,i,k,n,ac,dt,bc,bt)
            if max(p,w)>1e-12:result[0]=min(result[0],R+ss*min(0.,L+1/max(p,w)-1e-9))
            if m>1e-12:result[1]=min(result[1],R+ss*min(0.,1/m-H-1e-9))
    return result-2e-8

def field(axes,coeff,colat,lon):
    n=[colat.sin()*lon.cos(),colat.sin()*lon.sin(),colat.cos()]
    e=[colat.cos()*lon.cos(),colat.cos()*lon.sin(),-colat.sin()];b=[-lon.sin(),lon.cos(),arb(0)]
    zz=[arb(0) for _ in range(6)];i=0;dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    for l in range(7):
        for _ in range(2*l+1):
            a=axes[i];c=coeff[i];x=dot(a,n);u=dot(a,e);v=dot(a,b)
            p0,p1,d0,d1,h0,h1=arb(1),x,arb(0),arb(1),arb(0),arb(0)
            if l==0:p,d,h=p0,d0,h0
            else:
                for k in range(1,l):
                    p0,p1=p1,((2*k+1)*x*p1-k*p0)/(k+1)
                    d0,d1=d1,((2*k+1)*(p0+x*d1)-k*d0)/(k+1)
                    h0,h1=h1,((2*k+1)*(2*d0+x*h1)-k*h0)/(k+1)
                p,d,h=p1,d1,h1
            base=p-x*d
            for j,q in enumerate((p,d*u,d*v,base+h*u*u,h*u*v,base+h*v*v)):zz[j]+=c*q
            i+=1
    U,a,b,H,I,J=zz;v=1+(a*a+b*b)/U**2
    tr=(H+J-(H*a*a+2*I*a*b+J*b*b)/(U**2*v))/v.sqrt()
    gap=(tr*tr-4*(H*J-I*I)/v**2).sqrt()
    return (tr+gap)/2,(gap-tr)/2

def at(p,x):
    b=arb(0);c=arb(0)
    for a in reversed(p[1:]):b,c=a+2*x*b-c,b
    return p[0]+x*b-c

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=160
    files=lambda s:np.load(next(root.rglob(s)));src=files('complete-three-integral-contact-corrected-spherical-motion.npz');axes=files('analytic-reciprocal-sphere-6-0.npz')['axes']
    geom=files('correlated-signed-parallel-radius-with-all-remaining-angular-and-time-addresses.npz');R=float(geom['radius']);params=geom['boxes'];cut=geom['failed_code_runs'];lower=np.array([R,R]);result=[]
    z=files('global-two-moment-inverse-and-regular-parallel-boxes.npz');dy=mass.dy;ref=[dy(a[0]).union(dy(a[1])) for a in z['reference'][1:3]]
    inp=mass.build_samples(axes,np.vstack((src['coeff'],src['donor'])));n=768;I=mass.WorldGrid.axes(None,2*n,False,False);V=mass.grid(inp[:,:,-1],I);vv=mass.bounds(V,n)
    for j in np.unique(cut[:,0]):
        sub=cut[cut[:,0]==j];X=mass.grid(inp[:,:,j],I);T=mass.grid(inp[:,:,j+1]-inp[:,:,j],I);M=np.array([mass.bounds(X,n),mass.bounds(T,n),vv]);seclo=np.array([R,R]);count=0
        for bx in np.unique(sub[:,1]):
            rr=sub[sub[:,1]==bx];row=params[bx];smax=float((ref[1]/dy(row[-1])).sqrt().upper())+1e-8
            v=deficit(X,T,V,M,n,row,rr,smax,R);seclo=np.minimum(seclo,v);count+=sum(rr[:,3])
        lower=np.minimum(lower,seclo);result.append([j,*seclo,count]);print('DIRECTED LOWER RADII ON THE ACTUAL UNRESOLVED SECTION',result[-1],flush=True)
    del X,T,V
    st=files('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations'];model=files('area-and-total-mean-polynomials-on-the-whole-positive-mass-corridor.npz');delta=float(z['delta'])
    n=q['sample'];I=mass.WorldGrid.axes(None,2*n,False,False);V=mass.grid(inp[:,:,-1],I)[:,:n+1];proposal=[(1e5,None),(1e5,None)];a0=float(ref[0].mid());e0=float(ref[1].mid())
    for j in range(16):
        X=mass.grid(inp[:,:,j],I)[:,:n+1];T=mass.grid(inp[:,:,j+1]-inp[:,:,j],I)[:,:n+1];center,B=model['scalar_axis'+str(j)]
        for row in st[st[:,0]==j]:
            t=row[1];b=(row[3]+row[4])/2;u,g,h,a,k,c=X+t*T+b*V;v=1+(g*g+h*h)/u**2
            tr=(a+c-(a*g*g+2*k*g*h+c*h*h)/(u**2*v))/np.sqrt(v);gap=np.sqrt(np.maximum(0.,tr**2-4*(a*c-k*k)/v**2))
            curv=[(tr+gap)/2,(gap-tr)/2];A,M=[chebval2d(2*t-1,(b-center)/B,model[f+str(j)]) for f in ('A','M')]
            s=np.sqrt(e0/(M*M-4*np.pi*A));d=delta+(a0-s*M)/(4*np.pi)
            for l in range(2):
                iy,iz=np.unravel_index(np.argmax(curv[l]),curv[l].shape);val=s/curv[l][iy,iz]+(1-2*l)*d
                if val<proposal[l][0]:proposal[l]=(val,(j,row,int(iy),int(iz)))
    axes=[[dy(i) for i in row] for row in axes];upper=[];witnesses=[]
    for l,(est,(j,r,iy,iz)) in enumerate(proposal):
        a=dy(r[1]);b=dy(r[3]).union(dy(r[4]));cc=[(1-a)*dy(x)+a*dy(y)+b*dy(v) for x,y,v in zip(src['coeff'][j],src['coeff'][j+1],src['donor'])]
        kp,kn=field(axes,cc,arb.pi()*iy/n,arb.pi()*iz/n);k=[kp,kn][l];assert k>0
        center,B=model['scalar_axis'+str(j)];x=2*a-1;y=(b-dy(center))/dy(B);err=arb(0,1)*dy(float(model['err'+str(j)]))
        vals=[at([at([dy(z) for z in row],y) for row in model[key+str(j)]],x)+err for key in ('A','M')]
        area,mean=vals;E=mean*mean-4*arb.pi()*area;s=(ref[1]/E).sqrt();d=dy(delta)+(ref[0]-s*mean)/(4*arb.pi())
        bound=(s/k+(1-2*l)*d).upper();upper.append(float(bound)+1e-8);witnesses.append([j,float(r[1]),iy,iz,float(r[3]),float(r[4]),str(k),str(s),str(d),str(bound)])
        print('ONE TRUE PRINCIPAL FOCAL UPPER BOUND',l,est,witnesses[-1],flush=True)
    d0=.8141
    print('CONTINUOUS TWO-SIDED LOWER AND SPECIFIC FOCAL UPPER RADII',lower.tolist(),upper,'necessary common offset window',[(d0-upper[0])/.8,(upper[1]-d0)/1.2],'combined slack',1.2*upper[0]+.8*upper[1]-2*d0,flush=True)
    np.savez_compressed(out/'two-certified-normal-interval-ends-and-the-true-focal-witnesses.npz',lower=lower,upper=upper,sections=result,witnesses=np.array(witnesses,dtype=str))
if __name__=='__main__':main()
