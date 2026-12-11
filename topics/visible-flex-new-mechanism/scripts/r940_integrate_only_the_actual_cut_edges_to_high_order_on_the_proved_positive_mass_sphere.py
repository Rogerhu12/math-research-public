"""Replace only the 272 saved polygonal-cut boundary approximations by direct high-order Stokes integrals."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as cert

def gauss(k):
    x,w=np.polynomial.legendre.leggauss(k)
    def pol(a):
        b,c=arb(1),a
        for j in range(2,k+1):b,c=c,((2*j-1)*a*c-(j-1)*b)/j
        return c,k*(b-a*c)/(1-a*a)
    for v,t in zip(x,w):
        a=cert.dy(v)-arb('1e-14');b=cert.dy(v)+arb('1e-14');assert pol(a)[0]*pol(b)[0]<0
        z=a.union(b);wt=2/((1-z*z)*pol(z)[1]**2)
        assert abs(pol(z)[1])>0
    # The recurrence on an interval need not bound weights sharply. Refine each certified simple zero in Arb.
    ret=[]
    for v in x:
        a=cert.dy(v)-arb('1e-14');b=cert.dy(v)+arb('1e-14')
        for j in range(5):
            I=a.union(b);z=I.mid()-pol(I.mid())[0]/pol(I)[1];a=z.lower();b=z.upper()
        I=a.union(b);wt=1/((1-I**2)*pol(I)[1]**2)
        yy=cert.sm((1+I)/2);ww=cert.sm(wt);ret.append([yy,ww])
    return np.array(ret).T.copy()

@njit
def basis(x):
    w=np.ones(8)
    for i in range(8):
        for j in range(8):
            if j!=i:w[i]*=(x-(j-3))/(i-j)
    assert np.sum(np.abs(w))<2.5
    return w

@njit
def value(u,g,y,a,b,c,si,co):
    w=np.sqrt(u*u+g*g+y*y)
    return np.array([(-y+(-a*y+b*g)/w)/(w+u),si*(g+(-b*y+c*g)/w)/(w+u)-co])

@njit
def boundary(X,det,ix,iy,h,st,ct,nodes,weights):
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
            corr+=sign*h*np.dot(change,integ-linear);perimeter+=h*(abs(change[0])+abs(change[1]));count+=1
    return corr,perimeter,count

def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    def get(name):return np.load(next(root.rglob(name)))
    mass=get('true-gauss-polygonal-cut-root-values-and-continuum-enclosures.npz');src=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    old=json.loads(next(root.rglob('positive-mass-root-time-certificates.json')).read_text());new=json.loads(next(root.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    mom=get('global-two-moment-inverse-and-regular-parallel-boxes.npz');l,W,A=mom['global_fields']
    assert l>.104 and W<.814 and A<2.024
    # A shifted segment as a function on [-1,1] has real Bernstein derivative constant <=6h.
    n=q['angular'];h=np.pi/n;eta=1.2;s=6*h*np.sinh(eta);re=l-W*(np.cosh(s)-1);ww=np.sqrt(re**2-(W*np.sinh(s))**2)
    P=W*np.exp(s)*(1+A*np.exp(s)/ww)/(re+ww);maximum=(P+1)*np.exp(h*np.sinh(eta))
    nodes,weights=gauss(q['order']);quaderr=4*maximum*np.exp(-2*q['order']*eta)/(1-np.exp(-eta))
    # Each interpolated six-field value is within 2e-9: 8-point Lagrange in each angle,
    # Lebesgue sums <2.5, |8th derivative|<=6^8*4, 576/8! as single-variable remainder factor.
    dataerr=2e-9*((4+np.sqrt(3)*A/l)/(2*l)+(W+A)*(1+np.sqrt(3))/(4*l*l))
    assert quaderr<1e-9 and dataerr<2e-6 and 4*(6*h)**8*(576/40320)*3.5<2e-10
    certs=[(z[0],z[1],z[2],0.,0.,old['halfwidth'],-z[5],max(-z[6],z[7])) for z in old['proved']]
    certs +=[(z[0],z[1],z[2],z[3],z[4],new['new_halfwidth'],-z[5],z[6]) for z in new['proved']]
    cfgs=cert.build_samples(get('analytic-reciprocal-sphere-6-0.npz')['axes'],np.vstack((src['coeff'],src['donor'])))
    interp=cert.WorldGrid.axes(None,2*n,False,False);V=cert.grid(cfgs[:,:,-1],interp);st=np.array([cert.sm((arb.pi()*i/n).sin()) for i in range(n+1)]);ct=np.array([cert.sm((arb.pi()*i/n).cos()) for i in range(n+1)])
    st[0]=st[-1]=0;ct[0]=1;ct[-1]=-1;allpoints=[];covers=[];target=float(src['target'])
    for j in range(16):
        X=cert.grid(cfgs[:,:,j],interp);T=cert.grid(cfgs[:,:,j+1],interp)-X;oldpts=mass['stations'][mass['stations'][:,0]==j];pts={}
        for rec in oldpts:
            _,t,b,ol,oh,pl,pu,ce,miss=rec[:9];Y=X+t*T+b*V
            det=(np.rint((Y[3]*Y[5]-Y[4]**2)*2.**32)+.25)/2.**32;pos=det>0
            p=pos[:n];e=np.roll(p,-1,1);f=pos[1:n+1];g=np.roll(f,-1,1)
            ix,iy=np.where((p!=e)|(p!=f)|(p!=g));corr,per,count=boundary(Y,det,ix,iy,h,st,ct,nodes,weights)
            center=(pl+pu-miss)/2-corr;err=per*(dataerr+quaderr+4e-8)+2e-7
            low=center-err;high=center+miss+err
            assert low<pu and high>pl,(j,t,low,high,pl,pu)
            rate=max(z[6] for z in certs if z[0]==j and z[1]<=t<=z[2])
            L=max(ol,b+min(0.,low-target)/rate-1e-8);H=min(oh,b+max(0.,high-target)/rate+1e-8)
            assert L<=H;pts[t]=(L,H);allpoints.append([j,t,b,L,H,low,high,per,count,err,miss])
        ts=sorted(pts);orig=[z for z in certs if z[0]==j]
        for a,b in zip(ts,ts[1:]):
            z=next(z for z in orig if z[1]<=a<b<=z[2]);d=z[4];mid=(a+b)/2;cc=z[3]+d*(mid-(z[1]+z[2])/2);ha=(b-a)/2
            ll=max(-z[5],min(pts[a][0]-(cc-d*ha),pts[b][0]-(cc+d*ha))-z[7]/z[6]*ha-1e-8)
            hh=min(z[5],max(pts[a][1]-(cc-d*ha),pts[b][1]-(cc+d*ha))+z[7]/z[6]*ha+1e-8)
            covers.append([j,a,b,cc,d,ll,hh])
        print('ACTUAL HIGH-ORDER GAUSS CUT',j,'knot max width',max(z[1]-z[0] for z in pts.values()),flush=True)
        np.savez_compressed(out/'high-order-gauss-boundary-integrals-and-enclosed-physical-roots.npz',stations=allpoints,covers=covers)
    pp=np.array(allpoints);cc=np.array(covers)
    print('WHOLE DIRECT BOUNDARY ROOT',len(pp),len(cc),np.max(pp[:,6]-pp[:,5]),np.max(pp[:,9]),np.max(pp[:,4]-pp[:,3]),np.max(cc[:,6]-cc[:,5]),'ENDPOINTS',pp[[0,-1]].tolist(),flush=True)
if __name__=='__main__':main()
