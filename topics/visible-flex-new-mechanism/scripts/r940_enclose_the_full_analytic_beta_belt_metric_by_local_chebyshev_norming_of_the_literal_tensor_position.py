"""Continuous metric of the actual two-ended Beta belt. Each angular polynomial piece has a holomorphic continuation onto its own Bernstein ellipse. In the depth coordinate the residual after replacing the radial Jacobi function by its certified polynomial is an exact polynomial."""
import json,hashlib,sys
from pathlib import Path
from fractions import Fraction as F
from math import comb,factorial,ceil,log
import numpy as np
from flint import arb,arb_poly,fmpq,fmpq_poly,ctx
ctx.prec=288
def rational(x):return F(float(x))
def Q(x):
    t=x if isinstance(x,F) else F(x)
    return fmpq(t.numerator,t.denominator)
def A(x):return arb(Q(x))
def AP(p):return arb_poly([arb(p[i]) for i in range(p.degree()+1)])
def poly_sig(p):return [F(int(p[i].numerator),int(p[i].denominator)) for i in range(p.degree()+1)]
def bern_norm(p):
    a=poly_sig(p);n=len(a)-1
    return max([abs(sum(a[k]*F(comb(j,k),comb(n,k)) for k in range(j+1))) for j in range(n+1)] or [F(0)])
def NN(x):return max(0,float(x.upper()))*(1+1e-13)+1e-290
def cast(x,e):
    m=float(x.mid());assert abs(x-arb(m))<A(e),(x,m,e);return m
def ip(x,n):
    if n==0:return arb(1)
    u=ip(x,n//2);return u*u*x if n%2 else u*u
def system(D):
    ai,bi,cc=D['waist'];a=int(ai);b=int(bi);c=rational(cc);e,mu,L,p,_=map(rational,D['parameters']);p=int(p);h=e*L
    ea=eb=F(1)
    for i in range(a):ea*=F(2*(b+i),2*b+1+2*i)
    for i in range(b):eb*=F(2*(a+i),2*a+1+2*i)
    d=F(1769,2000)/(ea+eb-1);beta=F(factorial(a-1)*factorial(b-1),factorial(a+b-1))
    x=fmpq_poly([0,1]);one=fmpq_poly([1]);I=x**a*sum((comb(a+j-1,j)*(one-x)**j for j in range(b)),fmpq_poly([0]))
    rhox=Q(c)+Q(d)*I(one-x*x);rhoy=Q(c)+Q(d)*I(x*x);X=[AP(rhox.integral()),AP(rhoy.integral()),AP(rhoy)]
    def waist(t):
        s=t.sin();v=t.cos();rho=X[2](s);dr=A(2*d/beta)*ip(s,2*a-1)*ip(v,2*b-1)
        return ([[X[0](v),X[1](s),arb(0)],[arb(0),arb(0),arb(1)],[A(mu)*rho*v,A(mu)*rho*s,arb(0)]],
           [[-rho*s,rho*v,arb(0)],[arb(0)]*3,[A(mu)*(dr*v-rho*s),A(mu)*(dr*s+rho*v),arb(0)]],rho)
    T=one-x;S=x**3*(10-15*x+6*x*x);P=-(T-6*T**3+8*T**4-3*T**5);g=F(1,(p+1)*(p+2))
    aw=Q(h)*(x-S-P);ka=Q(h*h)*(Q(g)*x**(p+2)-Q(g)*S-Q(F(1,p+1))*P)
    fields=[one-S,aw,Q(h*h)*(x*x/2-S/2-P)-ka,S,Q(h)*P,ka]
    return dict(a=a,b=b,c=c,d=d,beta=beta,e=e,mu=mu,L=L,p=p,h=h,waist=waist,fields=fields)
def periodic_controls(D,g):
    W=D['world'];n=len(W);K=g['mu']*(g['L']**g['p']-1)
    vals=[]
    for v in W:
        scale=-(K+rational(v[1])**2)/rational(v[0]);vals.append([*map(rational,v[2:5]),*map(rational,v[8:11]),*[scale*rational(z) for z in v[11:14]]])
    index=np.arange(n);b=np.array(vals,dtype=object);sg=np.tile([1,-1,1],3);sh=np.tile([-1,1,1],3);b=(b+b[-index%n]*sg+b[(n//2-index)%n]*sh+b[(n//2+index)%n]*sg*sh)/4
    t=2*np.pi*np.arange(n//2+1)/n;symbol=(2416+2382*np.cos(t)+240*np.cos(2*t)+2*np.cos(3*t))/5040
    def solve(y):return np.fft.irfft(np.fft.rfft(np.asarray(y,dtype=float),axis=0)/symbol[:,None],n=n,axis=0)
    def residual(y):
        z=2416*y
        for j,w in ((1,1191),(2,120),(3,1)):z+=w*(np.roll(y,j,axis=0)+np.roll(y,-j,axis=0))
        return b-z/5040
    exact=np.frompyfunc(rational,1,1);x=exact(solve(b));x+=exact(solve(residual(x)))
    er=NN(A(np.max(abs(residual(x))))*arb(n).sqrt()*5040/272);xx=x.astype(float);conv=float(np.max(abs(x-exact(xx))))
    return xx.reshape(n,3,3),1.0000001*(er+conv)+1e-28
def derivative_bounds(a,k,scale,err,R):
    # The kth derivative of a cardinal spline has coefficients scale^k times its kth forward differences.
    ds=[];v=a.copy()
    for j in range(k+1):
        ds.append((np.max(abs(v))+2**j*(err+(j+1)*5e-16*(np.max(abs(a))+1e-16))+1e-26)*(scale**j));v=np.roll(v,-1,axis=0)-v
    return [1.00001*sum(ds[j+i]*R**i/factorial(i) for i in range(k+1-j))+1e-20 for j in (0,1)]
def radial(g,nr,ns):
    x=fmpq_poly([0,1]);fields=g['fields'][:];h=g['h'];window=(4*x*(1-x))**3
    fields.extend(window*comb(nr-1,j)*x**j*(1-x)**(nr-1-j) for j in range(nr))
    pair=[fields,[f.derivative()/Q(h) for f in fields]];mat=[];bound=[];S=[(1-(arb.pi()*j/ns).cos())/2 for j in range(ns+1)]
    for lst in pair:
        mat.append(np.stack([[cast(AP(f)(t),F(1,10**13)) for t in S] for f in lst],axis=1))
        bound.append([NN(A(bern_norm(f))) for f in lst])
    a=[F(1),F(0)];h2=h*h*g['mu'];p=g['p'];L=g['L']
    for j in range(27):a.append(h2*(a[j]-(L**p*a[j-p] if j>=p else 0))/((j+1)*(j+2)))
    J=fmpq_poly([Q(v) for v in a]);res=J.derivative().derivative()-Q(h2)*(1-Q(L**p)*x**p)*J
    # Integration twice from zero and sup|h²K|<1 bounds the remainder by twice the forcing.
    assert h2*(1+L**p)<1
    e=2*sum(abs(v) for v in poly_sig(res));jmin=F(1)-sum(abs(v) for v in a[1:])-e;assert jmin>0
    jp=[cast(AP(J)(v),F(1,10**14)) for v in S]
    return mat,np.asarray(bound),np.array(jp),e,jmin,max(2*J.degree(),2*max(f.degree() for f in fields))
def weights(v,k,der,scale,center):
    # On the closed real cell 0<=v<=1 use its own polynomial, including both endpoints.
    out=[]
    for j in range(k+1):
        z=sum(((-1)**l*comb(k+1,l)*(v+(j-l))**(k-der) for l in range(j+1)),arb(0))*scale**der/factorial(k-der)
        out.append(cast(z,F(1,10**13)) if der else cast(z,F(1,2**52)))
    return np.array(out)
def run(cfg,D,coeff):
    g=system(D);raw,err=periodic_controls(D,g);nr=coeff.shape[0];nc=coeff.shape[1];ng=len(raw);cells=int(np.lcm(ng,nc));ns=cfg['depth_nodes'];R=F(1,250);rr=float(R);pi=arb.pi()
    # Exact upper bound of |rho'| in the strip follows from |sin|²+|cos|²=cosh(2 Im z).
    a,b,mu=g['a'],g['b'],g['mu'];power=2*(a+b-1)
    dr=A(2*g['d']/g['beta'])*((A(2*R)).cosh()**(power//2))*((A(F(2*a-1,power))**(2*a-1)*A(F(2*b-1,power))**(2*b-1)).sqrt())
    rho=A(g['c']+g['d'])+A(R)*dr;rho_min=A(g['c'])-A(R)*dr;assert rho_min>0
    Mx=NN(A(g['c']+g['d'])+A(R)*rho*A(R).cosh());u=NN(rho*A(R).cosh());v=NN(A(mu)*(dr+rho)*A(R).cosh())
    pair=[derivative_bounds(raw[:,i,:],7,NN(arb(ng)/(2*pi)),err,rr) for i in range(3)]
    ctl=[derivative_bounds(x,5,NN(arb(nc)/(2*pi)),0,rr) for x in coeff]
    field=np.array([[Mx,u],[1.,0.],[float(mu)*u,v],*pair,*ctl])*1.0001
    mat,B,jp,ej,jmin,nrad=radial(g,nr,ns);sB=np.sum(B[1]*field[:,0]);tB=np.sum(B[0]*field[:,1])/float(rho_min.lower())
    bound=10*(1+sB+tB)**2;eta=28;assert (A(eta)+1/A(eta))/2*pi/cells<A(R)
    nang=1
    while 4*bound/((eta-1)*eta**nang)>1e-10:nang+=1
    nt=4*nang;tail=4*bound/((eta-1)*eta**nang);aamp=1/(1-nang*float(pi.upper())/(2*nt));ramp=1/(1-nrad*float(pi.upper())/(2*ns))
    assert ns>2*nrad and aamp>1 and ramp>1
    eps_j=NN(A(ej));jden=float(A(jmin).lower())
    print(json.dumps(dict(cells=cells,nt=nt,ns=ns,degree=[nang,nrad],analytic_bound=bound,chebyshev_tail=tail,amplification=[aamp,ramp],jacobi_error=eps_j,Jmin=jden,cardinal_control_error=err)),flush=True)
    tt=[(1-(pi*j/nt).cos())/2 if j not in (0,nt) else arb(j//nt) for j in range(nt+1)]
    periods=[cells//ng,cells//nc];ww=[]
    for cc,k in [(ng,7),(nc,5)]:
        ncells=cells//cc;sc=arb(cc)/(2*pi)
        ww.append(np.array([[[weights((m+f)/ncells,k,o,sc,0) for o in [0,1]] for f in tt] for m in range(ncells)]))
    # A cardinal basis and its first derivative carry separately verified weight radii.
    # Accumulating coefficients, binary BLAS and all final scalar operations are bounded using one common absolute radius for each row.
    maxraw=float(np.max(abs(raw)));maxctrl=float(np.max(abs(coeff)))
    # Derivative weights sum exactly to zero. Subtract the first nearby control before all floating contractions.
    spread7=7*np.max(abs(raw-np.roll(raw,-1,axis=0)))+15*err+1e-13
    spread5=5*np.max(abs(coeff-np.roll(coeff,-1,axis=1)))+1e-13
    e0=2e-15*(8*maxraw+6*maxctrl)+2*err+1e-13
    e1=2e-13*(8*spread7+6*spread5)+20*ng*err+2e-15*(ng*spread7+nc*spread5)+1e-13
    av=np.sum(B[1])*(e0+3e-14*np.max(field[:,0]))+np.sum(field[:,0])*1e-13
    at=np.sum(B[0])*(e1+3e-14*np.max(field[:,1]))+np.sum(field[:,1])*1e-13
    # Overestimation for the normalized angular derivative includes error in its divisor.
    tmin=float(A(g['c']).lower());at=at/tmin
    worst=0;realmax=0;done=0
    group=cfg['batch_cells'];parts=cfg['shards'];chunk=[k for k in range(cells) if k%parts==cfg['shard']]
    for i0 in range(0,len(chunk),group):
        ids=np.array(chunk[i0:i0+group]);ind=np.repeat(ids,nt+1);local=np.tile(np.arange(nt+1),len(ids));points=[(int(i)+t)*2*pi/cells for i in ids for t in tt]
        base=[g['waist'](t) for t in points];rho0=np.array([cast(v[2],F(1,10**13)) for v in base]);XY=np.array([[[[cast(f,F(1,10**13)) for f in vv] for vv in v[o]] for v in base] for o in [0,1]])
        ids7=(ind[:,None]//periods[0]+4-np.arange(8)[None,:])%ng;ids5=(ind[:,None]//periods[1]-np.arange(6)[None,:])%nc;der=[]
        for o in [0,1]:
            row7=raw[ids7];row5=coeff[:,ids5,:]
            if o:row7=row7-row7[:,:1];row5=row5-row5[:,:,:1]
            f7=np.einsum('ij,ijab->iab',ww[0][ind%periods[0],local,o],row7);f5=np.einsum('ij,aijb->iab',ww[1][ind%periods[1],local,o],row5)
            ang=np.concatenate([XY[o],f7,f5],axis=1).transpose(1,0,2).reshape(len(g['fields'])+nr,-1)
            der.append((mat[1-o]@ang).reshape(ns+1,len(points),3))
        U=der[0];T=der[1]/rho0[None,:,None];norm=max(float(np.max(abs(U))),float(np.max(abs(T))))
        gg=np.sum(U*U,axis=2)-1;hh=np.sum(T*T,axis=2)-jp[:,None]**2;cc=np.sum(U*T,axis=2)
        e=(abs(gg+hh)+np.hypot(gg-hh,2*cc))/2;worst=max(worst,float(e.max()));realmax=max(realmax,norm);done+=len(ids)
    at+=1.001e-13*(realmax+1)/tmin
    arith=(realmax+av+at)*12*(av+at)+2e-13*(1+realmax)**2+4*(eps_j+1e-14)
    result=1.000001*(aamp*ramp*(worst+arith)+(aamp+1)*tail)/(jden**2)
    return dict(angles_done=done,cells=cells,shard=cfg['shard'],shards=parts,largest_node=worst,node_roundoff=arith,sample_vectors=realmax,angular_tail=tail,relative_Gram_upper=result,below_one_ppm=bool(result<1e-6))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());cfg['shard']=int(sys.argv[4]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in Path(sys.argv[2]).rglob('*.npz')}
    D=np.load(files[cfg['source']]);C=np.load(next(f for f in files.values() if f.name=='gauss-corrected-beta-belt-with-fixed-two-ended-jets.npz'))
    assert C['controls'].tolist()==[384,14]
    print(json.dumps(dict(member=hashlib.sha256(Path(C.zip.filename).read_bytes()).hexdigest())),flush=True)
    result=run(cfg,D,C['coefficients'].reshape(14,384,3));print(json.dumps(result),flush=True)
    (out/f"enclosed-beta-belt-angular-class-{cfg['shard']}.json").write_text(json.dumps(result))
if __name__=='__main__':main()
