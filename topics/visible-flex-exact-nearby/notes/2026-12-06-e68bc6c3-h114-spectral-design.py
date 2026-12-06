"""Floating spectral design for the R460 single-harmonic height path.
Use: python this_script.py --scale 1 --nr 97 --nm 38 --rmin 0.0001220703125 --tag /tmp/h114-spectral
Outputs a diagnostic NPZ and the frozen binary64 Chebyshev coefficients as JSON.
All residual samples printed here are numerical design diagnostics.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import argparse
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import bmat, csc_matrix
from scipy.sparse.linalg import splu
from scipy.fft import dct
from numpy.polynomial import chebyshev as ch

q = np.array([0.,-57/80000])
def geom_one(r,y,states=False):
    p,v,h,E=y;t=r*r;inv=1/E;d=3+v;w=(4+v)*inv-16;Q=t**3*p*p
    G=w*w*(1-16*Q)-16*t*h*h*inv*(16-inv)
    fac=16*d*d/G
    g=fac*((h*inv)**2-t*t*p*p*w*w)
    vx=d*(inv*(v*(8+v)-16*(E-1))+16*t*g)/(-w)
    l=fac*(inv-256*Q)-1
    if states:return np.array([p*v,vx,h*l,2*t*E*g])
    rp=t*p;fr=r*rp*(4+v);gam=r*g;zr=r*h;rg=r*np.sqrt(E)
    return [E,gam,g/E, (h*(1+l)-gam*zr)/E,
            (rp*((3+v)*(4+v)+vx)-gam*fr)/E,h/E,fr/(r*E)-16*rp,
            -4*(fr-r*rp)/rg,zr/np.sqrt(E),fr/np.sqrt(E),-4*r*rp]
def setup(nr,nm,rmin):
    ii=np.arange(nr);x=np.cos(np.pi*ii/(nr-1));r=(1+rmin+(1-rmin)*x)/2
    cc=np.ones(nr);cc[[0,-1]]=2;cc*=(-1.)**ii
    dif=x[:,None]-x
    D=(cc[:,None]/cc)/(dif+np.eye(nr));D-=np.diag(D.sum(axis=1));D*=2/(1-rmin)
    DD=D@D
    sol=solve_ivp(lambda x,y:geom_one(np.exp(x),y,True),[0,np.log(rmin)-.05],
      [.01892,1.5,1.566911390669948371,3.4],method="DOP853",rtol=2.23e-14,atol=1e-15,dense_output=True)
    if not sol.success:raise ArithmeticError(sol.message)
    E,gam,K,l0,l1,c0,c1,M1,u0,u1,t1=geom_one(r,sol.sol(np.float64(np.log(r))))
    blocks=[[None]*nm for _ in range(nm)]
    def add(i,j,A):
        if i>=nm:return
        blocks[i][j]=A.copy() if blocks[i][j] is None else blocks[i][j]+A
    eye=np.eye(nr);g=np.sqrt(E)
    def scale(f,A):return f[:,None]*A
    for j in range(nm):
        m=4*j
        U=scale(1/g,D);V=scale(-m/r,eye)
        L=scale(1/E,DD-scale(gam,D));C=scale(1/(r*E),D)-scale(m*m/r**2,eye)
        M=scale(-m/(r*g),D-scale(1/r,eye))
        add(j,j,scale(c0,L)+scale(l0,C)+scale(2*K*u0,U))
        co=(scale(c1,L)+scale(l1,C)+scale(2*K*u1,U))*.5
        si=-scale(M1,M)+scale(K*t1,V)
        add(abs(j-1),j,co+si);add(j+1,j,co-si)
    for k in range(nm):
        for j in range(max(0,k-1),min(nm,k+2)):
            x0=blocks[k][j]
            if x0 is None:continue
            x0[[0,-1]]=0
            if k==j:
                x0[0,0]=1;x0[-1]=rmin*D[-1];x0[-1,-1]-=4*j
            blocks[k][j]=csc_matrix(x0)
    lu=splu(bmat(blocks,format="csc"),permc_spec="NATURAL")
    return r,D,DD,sol,lu
def fourier(r,b,br,brr,sol):
    E,gam,K,l0,l1,c0,c1,M1,u0,u1,t1=geom_one(r,sol.sol(np.log(r))); nm=len(b)
    ar=np.arange(nm)[:,None]*4;g=np.sqrt(E)
    U=br/g;V=-ar*b/r;L=(brr-gam*br)/E;C=br/(r*E)-ar*ar*b/(r*r);M=-ar*(br-b/r)/(r*g)
    lin=np.zeros((2*nm+1,len(r)),dtype=b.dtype);non=np.zeros_like(lin)
    for k in range(nm):
        lin[k]+=c0*L[k]+l0*C[k]+2*K*u0*U[k]
        co=(c1*L[k]+l1*C[k]+2*K*u1*U[k])/2;si=-M1*M[k]+K*t1*V[k]
        lin[abs(k-1)]+=co+si;lin[k+1]+=co-si
        for j in range(nm):
            co=(L[k]*C[j]+K*U[k]*U[j])*.5;si=(-M[k]*M[j]+K*V[k]*V[j])*.5
            non[abs(k-j)]+=co+si;non[k+j]+=co-si
    return lin,non
def ck(r,b,D,DD,sol):
    l,qv=fourier(r,b,b@D.T,b@DD.T,sol);return qv
def main(nr,nm,rmin,cut,tag):
    r,D,DD,sol,lu=setup(nr,nm,rmin)
    B=np.zeros((nm,nr));B[:len(q),0]=q;v=lu.solve(B.ravel()).reshape(nm,nr)
    for it in range(9):
        nv=ck(r,v,D,DD,sol)[:nm];Y=-nv;Y[:,0]=B[:,0];Y[:,-1]=0
        new=lu.solve(Y.ravel()).reshape(nm,nr);print(it,np.max(abs(new-v)),flush=True);v=new
    v=np.longdouble(v); rr=np.longdouble(r)
    def spectral(v):
        aa=dct(v,type=1,axis=1)/(nr-1);aa[:,[0,-1]]/=2
        jets=[]
        for o in [1,2]:
            cc=np.zeros_like(aa);dc=np.array([ch.chebder(row,m=o,scl=2/(1-rmin)) for row in aa]);cc[:,:dc.shape[1]]=dc;cc[:,[0,-1]]*=2
            jets.append(dct(cc,type=1,axis=1)/2)
        return aa,jets[0],jets[1]
    for it in range(12):
        _,br,brr=spectral(v);l,nq=fourier(rr,v,br,brr,sol);res=-(l+nq)[:nm];res[:,0]=np.longdouble(B[:,0])-v[:,0];res[:,-1]=-rr[-1]*br[:,-1]+4*np.arange(nm)*v[:,-1]
        dv=lu.solve(np.float64(res).ravel()).reshape(nm,nr);v+=dv
        if it in [0,1,2,5,11]:print("refine",it,float(np.max(np.sum(abs(res[:,1:-1]),axis=0))),float(np.max(abs(dv))),flush=True)
    coeff=spectral(v)[0]
    if cut>0:coeff[:,cut:]=0
    for j in range(nm):
        coeff[j,0]+=(q[j] if j<len(q) else 0)-sum(coeff[j])
    rf=np.linspace(rmin,1,2049);xf=(2*rf-1-rmin)/(1-rmin)
    a,b,c=[ch.chebval(xf,np.array([ch.chebder(row,m=k,scl=2/(1-rmin)) for row in coeff]).T,tensor=True) for k in range(3)]
    lin,non=fourier(rf,a,b,c,sol);mag=np.sum(abs(lin+non),axis=0)
    for x in [0.005,.02,.1,.5,.8,.9,.98,.9999]:
        i=min(np.searchsorted(rf,x),2048);print("sample",rf[i],mag[i])
    for x in [.01,.05,.3,.8]:print("sup",x,mag[rf>x].max(),np.trapezoid(mag[rf>x],rf[rf>x]))
    print("tail",np.max(abs(coeff[:,-5:])),coeff[1,-9:],flush=True)
    np.savez(tag,coeff=coeff,rmin=rmin,nm=nm,nr=nr)
    if (nm,nr,rmin)==(38,97,1/8192):
        import base64,json
        frozen=np.ascontiguousarray(coeff[:,1:],dtype="<f8")
        packet=dict(modeCount=nm,radialDegree=nr-1,rminNumerator=1,rminDenominator=8192,
            encoding="little-endian binary64, fourfold Fourier mode then Chebyshev T_1 through T_96",
            exactBoundary={"denominator":80000,"numerators":[0,-57],"scale":float(q[1]/(-57/80000))},
            data=base64.b64encode(frozen.tobytes()).decode())
        with open(tag+".json","w",encoding="utf-8") as dst:
            json.dump(packet,dst,separators=(",",":"));dst.write("\n")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--scale",type=float,choices=[1,.5],default=1);p.add_argument("--nr",type=int,default=97);p.add_argument("--nm",type=int,default=28);p.add_argument("--rmin",type=float,default=.001);p.add_argument("--cut",type=int,default=0);p.add_argument("--tag",default="/tmp/Astra-high-seven")
    args=p.parse_args();q*=args.scale;main(args.nr,args.nm,args.rmin,args.cut,args.tag)
