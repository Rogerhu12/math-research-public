"""Compute the signed Gauss mass from actual high-order contour integrals and reprice each new physical root."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import ctx,arb
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as cert
from r940_integrate_only_the_actual_cut_edges_to_high_order_on_the_proved_positive_mass_sphere import basis,value,gauss
from r940_integrate_the_gauss_transgression_over_an_actual_continuous_polygonal_parabolic_cut import triangle_fraction
@njit
def ordered_boundary(X,det,ix,iy,h,st,ct,nodes,weights):
    count=0;corr=0.;perimeter=0.;N=X.shape[1];uv=np.array([[0.,0.],[0.,1.],[1.,0.],[1.,1.]])
    for k in range(len(ix)):
        i=ix[k];j=iy[k];vals=np.empty((4,2));dd=np.zeros(4)
        for e in range(4):
            I=i+e//2;J=(j+e%2)%N;vals[e]=value(X[0,I,J],X[1,I,J],X[2,I,J],X[3,I,J],X[4,I,J],X[5,I,J],st[I],ct[I]);dd[e]=det[I,J]
        for which in range(2):
            ids=np.array([0,2,3]) if which==0 else np.array([0,3,1]);node=np.zeros((2,2));vv=np.zeros((2,2));k0=0
            for a in range(3):
                b=ids[a];c=ids[(a+1)%3]
                if (dd[b]>0)==(dd[c]>0):continue
                t=dd[b]/(dd[b]-dd[c]);node[k0]=(1-t)*uv[b]+t*uv[c];vv[k0]=(1-t)*vals[b]+t*vals[c];k0+=1
            if not k0:continue
            assert k0==2;change=node[1]-node[0]
            if which==0:gx=dd[2]-dd[0];gy=dd[3]-dd[2]
            else:gx=dd[3]-dd[1];gy=dd[1]-dd[0]
            sign=1 if change[0]*(-gy)+change[1]*gx>=0 else -1
            linear=(vv[0]+vv[1])/2;integ=np.zeros(2)
            for z in range(len(nodes)):
                p=node[0]+nodes[z]*change;L=basis(p[0]);R=basis(p[1]);a=np.zeros(6)
                for e in range(8):
                    for f in range(8):
                        a+=L[e]*R[f]*X[:,(i+e-3)%N,(j+f-3)%N]
                ds=p[0]*h;ss=ds*(1-ds*ds/6+ds**4/120);cs=1-ds*ds/2+ds**4/24-ds**6/720
                sn=st[i]*cs+ct[i]*ss;cn=ct[i]*cs-st[i]*ss
                integ+=weights[z]*value(a[0],a[1],a[2],a[3],a[4],a[5],sn,cn)
            corr+=sign*h*np.dot(change,integ);perimeter+=h*(abs(change[0])+abs(change[1]));count+=1
    return corr,perimeter,count

@njit
def numerical_mass(B,V,t,st,h,n):
    p=0.;der=0.
    for i in range(1,n):
        for j in range(2*n):
            U=B[0,i,j]+t*V[0,i,j];g=B[1,i,j]+t*V[1,i,j];k=B[2,i,j]+t*V[2,i,j]
            a=B[3,i,j]+t*V[3,i,j];b=B[4,i,j]+t*V[4,i,j];c=B[5,i,j]+t*V[5,i,j];dt=a*c-b*b
            if dt>=0:continue
            r2=U*U+g*g+k*k;f=U*dt/(r2*np.sqrt(r2));p-=st[i]*f
            dp=V[3,i,j]*c+a*V[5,i,j]-2*b*V[4,i,j]
            d0=U*V[0,i,j]+g*V[1,i,j]+k*V[2,i,j];der-=st[i]*((V[0,i,j]*dt+U*dp)/(r2*np.sqrt(r2))-3*f*d0/r2)
    return 4*np.pi+p*h*h,der*h*h

@njit
def sign_cost(D,det,X,n,h,st):
    M=(np.max(np.abs(D))+3e-8)/(1-12*h)+1e-7;UM=(np.max(np.abs(X[0]))+2e-9)/(1-6*h)+1e-8
    miss=0.;polar=0.;local=0;alls=n*2*n
    for i in range(n):
        for j in range(2*n):
            z=(j+1)%(2*n);f0=det[i,j];f1=det[i,z];f2=det[i+1,j];f3=det[i+1,z]
            diag=abs(D[i,j]+D[i+1,z]-D[i,z]-D[i+1,j])/4+3e-8
            err=36*M*h*h+diag;low=min(f0,f1,f2,f3);high=max(f0,f1,f2,f3)
            if low>err or high< -err:continue
            local+=1;sec=0.
            for k in (i,i+1):
                for l in (j,z):
                    f=D[k,l];sec=max(sec,abs(D[(k-1)%(2*n),l]-2*f+D[(k+1)%(2*n),l])/h**2,
                                        abs(D[k,(l-1)%(2*n)]-2*f+D[k,(l+1)%(2*n)])/h**2)
            # Either second coordinate derivative changes by at most 12^3 M h to the nearest corner.
            sec=min(144*M,sec+12**4*M*h*h/12+12**3*M*h+5e-8/h**2+1e-8)
            er=sec*h*h/4+diag
            U=min(X[0,i,j],X[0,i,z],X[0,i+1,j],X[0,i+1,z])-9*UM*h*h-1e-9;assert U>.085
            for f,g,k in ((f0,f2,f3),(f0,f3,f1)):
                area=triangle_fraction(f,g,k,er)-triangle_fraction(f,g,k,-er)
                miss+=h*h/2*(max(0.,area)+3e-8)*min(1.,max(st[i],st[i+1])+h/2)*er/U**2
    for i in (0,n):
        for j in range(2*n):
            a=det[i,j];b=det[i,(j+1)%(2*n)]
            if max(a,b)<0:polar+=h
            elif min(a,b)<0:polar+=h*abs(min(a,b))/abs(a-b)
    return miss+2e-7,polar,local

def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());rt=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);get=lambda f:np.load(next(rt.rglob(f)))
    src=get('complete-three-integral-contact-corrected-spherical-motion.npz');data=get('analytic-reciprocal-sphere-6-0.npz')
    old=json.loads(next(rt.rglob('positive-mass-root-time-certificates.json')).read_text());new=json.loads(next(rt.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    certs=[(int(z[0]),z[1],z[2],0.,0.,old['halfwidth'],-z[5]) for z in old['proved']]
    certs +=[(int(z[0]),z[1],z[2],z[3],z[4],new['new_halfwidth'],-z[5]) for z in new['proved']]
    inp=cert.build_samples(data['axes'],np.vstack((src['coeff'],src['donor'])));target=float(src['target'])
    n=q['angular'];h=np.pi/n;assert n==512;I=cert.WorldGrid.axes(None,2*n,False,False);V=cert.grid(inp[:,:,-1],I)
    a=[arb.pi()*i/n for i in range(n+1)];st=np.array([cert.sm(x.sin()) for x in a]);ct=np.array([cert.sm(x.cos()) for x in a]);st[0]=st[-1]=0;ct[0]=1;ct[-1]=-1;order=q["gauss_order"];assert order==16;nodes,weights=gauss(order)
    # The old physical cut certificate used these same interpolation, angular-strip and one-form error prices.
    l,W,A=get('global-two-moment-inverse-and-regular-parallel-boxes.npz')['global_fields'];s=6*h*np.sinh(1.2);re=l-W*(np.cosh(s)-1);ww=np.sqrt(re*re-(W*np.sinh(s))**2)
    C=(1+W*np.exp(s)*(1+A*np.exp(s)/ww)/(re+ww))*np.exp(h*np.sinh(1.2))
    ee=4*C*np.exp(-2*order*1.2)/(1-np.exp(-1.2))+2e-9*((4+np.sqrt(3)*A/l)/(2*l)+(W+A)*(1+np.sqrt(3))/(4*l*l))+4e-8
    oldpts=get('high-order-gauss-boundary-integrals-and-enclosed-physical-roots.npz')['stations'];rr=[];compare=[]
    def physical(B,b):
        Y=B+b*V;D=Y[3]*Y[5]-Y[4]**2;det=(np.rint(D*2.**32)+.25)/2.**32;P=det>0
        u=P[:n];v=np.roll(u,-1,1);e=P[1:n+1];f=np.roll(e,-1,1);ix,iy=np.where((u!=v)|(u!=e)|(u!=f));bound,per,count=ordered_boundary(Y,det,ix,iy,h,st,ct,nodes,weights)
        miss,polar,_=sign_cost(D,det,Y,n,h,st);err=per*ee+5e-7
        return 4*np.pi-polar-bound-err,4*np.pi-polar-bound+err+miss,per,count,err,miss
    for j in range(16):
        X=cert.grid(inp[:,:,j],I);T=cert.grid(inp[:,:,j+1]-inp[:,:,j],I);previous=0.
        sg=[z for z in certs if z[0]==j];rows=oldpts[oldpts[:,0]==j];control=rows[len(rows)//2]
        m=physical(X+control[1]*T,control[2]);assert m[0]<control[6] and m[1]>control[5],(j,m,control[5:7]);compare.append([j,*m,control[5],control[6]])
        for t in sorted(set(np.arange(q['time_parts']+1)/q['time_parts'])|{x for z in sg for x in z[1:3]}):
            which=[z for z in sg if z[1]<=t<=z[2]];intv=[(z[3]+z[4]*(t-(z[1]+z[2])/2),z[5],z[6]) for z in which];lo=max(c-w for c,w,k in intv)+2e-10;hi=min(c+w for c,w,k in intv)-2e-10
            B=X+t*T;b=np.clip(previous,lo,hi);step=4
            for _ in range(12):
                mm,der=numerical_mass(B[:,::step,::step],V[:,::step,::step],b,st[::step],step*h,n//step);assert der<-.05
                nb=np.clip(b-(mm-target)/der,lo,hi)
                if abs(b-nb)<3e-10:break
                b=nb
            for it in range(3):
                y=physical(B,b);rate=max(x[2] for x in intv);res=(y[0]+y[1])/2-target
                if abs(res)<max(1e-6,(y[1]-y[0])*.7) or it==2:break
                b=np.clip(b-res/der,lo,hi)
            L=max(lo-1e-9,b+min(0.,y[0]-target)/rate-1e-8);H=min(hi+1e-9,b+max(0.,y[1]-target)/rate+1e-8)
            assert L<=H;rr.append([j,t,b,L,H,*y]);previous=b
        r=np.array(rr);sel=r[r[:,0]==j];print('CENTERED TRUE SPHERICAL ROOT SEGMENT',j,len(sel),max(sel[:,4]-sel[:,3]),max(sel[:,6]-sel[:,5]),flush=True)
        np.savez_compressed(out/'recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz',stations=rr,matching_cuts=compare)
    print('WHOLE CENTERED TRUE GAUSS MASS STATIONS',len(rr),max(r[:,4]-r[:,3]),max(r[:,6]-r[:,5]),max(r[:,-1]),flush=True)
if __name__=='__main__':main()
