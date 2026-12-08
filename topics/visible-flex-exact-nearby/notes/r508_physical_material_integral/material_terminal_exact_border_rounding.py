"""Directed formation of the two scaled metric/source columns on the physical P6 clock."""
import argparse,bisect,hashlib,json
from pathlib import Path
import numpy as np
from gmpy2 import mpq as Q
from material_terminal_moments import Bank,MomentMeridian
from material_terminal_exact_moment_rounding import polynomials,powers,twofold,transform,samples13

def weighted(l,r,u,v,a,b,c):
    l,r,u,v,a,b=map(Q,map(float,(l,r,u,v,a,b)))
    cl,cr=map(Q,map(float,c[:2]));h=r-l
    p=polynomials((a+b-r-l)/h,(b-a)/h,12)
    z=powers((a+b-cl-cr)/(cr-cl),(b-a)/(cr-cl));y=powers((a+b-u-v)/(v-u),(b-a)/(v-u))
    out=[]
    for start in (3,7):
        g=[sum((Q(float(c[start+j]))*z[j][i] for j in range(i,3)),Q(0)) for i in range(3)]
        mid=np.empty((13,4),dtype=np.longdouble);rad=np.empty_like(mid)
        for k,row in enumerate(p):
            dots=[sum((row[i]/(1+i+t) for i in range(t%2,len(row),2)),Q(0)) for t in range(6)]
            for j,poly in enumerate(y):
                v0=sum((yy*gg*dots[ii+kk] for ii,yy in enumerate(poly) for kk,gg in enumerate(g)),Q(0))
                mid[k,j],rad[k,j]=twofold((2*k+1)*(b-a)/h*v0)
        out.append((mid,rad))
    return out

def add(A,E,yr,tm):
    M,R=tm;z=yr.astype(np.longdouble);v=M@z
    E+=(R+3e-18*abs(M))@abs(z)+2e-18*(abs(A)+abs(v))+1e-275
    A+=v

def basis_prices(P,err,m):
    v=m.val.astype(np.longdouble);d=m.der.astype(np.longdouble)
    # Expand each P_k in the actual endpoint and integrated Legendre basis.
    ev=0.;ed=0.
    for k in range(7):
        p=(-1)**k*v[:,0]+v[:,1]
        for n in range(2+k%2,k+1,2):p+=(2*n-1)*v[:,n]
        ev=max(ev,np.max(abs(p-P[:,k])+err[:,k]+3e-17))
        if k<6:
            dp=np.ones(len(p)) if k==0 else d[:,k+1]/2
            ed=max(ed,np.max(abs(dp-P[:,k])+err[:,k]+3e-17))
    x=abs(P[:,1]);e=err[:,1];p=abs(P[:,12]);f=err[:,12]
    lo=(1-(x+e)**2)/(169*(p+f)**2)*(1-3e-16)
    hi=(1-np.maximum(0,x-e)**2)/(169*(p-f)**2)*(1+3e-16)
    w=m.weights.astype(np.longdouble)
    return [float(7*ev)*(1+1e-12),float(6*ed)*(1+1e-12),
        float(max(np.max(w/lo-1),np.max(1-w/hi))+3e-17)*(1+1e-12)]

def run(o):
    if np.finfo(np.longdouble).eps>1.1e-19:raise ArithmeticError("extended precision required")
    for f,s in ((o.nodes,'83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'),(o.clock,'f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d')):
        if hashlib.sha256(f.read_bytes()).hexdigest()!=s:raise ValueError("different physical clock")
    nodes=np.load(o.nodes);B=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    P,pe=samples13();m=MomentMeridian(354,6);peak=np.zeros(4);mag=peak.copy()
    for l,r in zip(nodes[o.first:o.end],nodes[o.first+1:o.end+1]):
        A=np.zeros((13,4,355),dtype=np.longdouble);E=A.copy()
        i=bisect.bisect_right(B.starts,l)-1;k=bisect.bisect_right(B.clock[:,0],l)-1;a=l
        while a<r:
            u,v=B.rows[i][0][:2];c=B.clock[k];b=min(r,c[1],v)
            if not (u<=a<b and c[0]<=a):raise ValueError("missing metric interval")
            t,g=weighted(l,r,u,v,a,b,c);y=B.data(i)
            for j,tm in enumerate((t,g,t)):add(A[:,j],E[:,j],y[:,4+j,:355],tm)
            a=b;i+=int(b==v);k+=int(b==c[1])
        for tape in B.borders:
            i=bisect.bisect_right(tape.starts,l)-1;a=l
            while a<r:
                u,v=tape.rows[i][:2];b=min(r,v)
                if not u<=a<b:raise ValueError("missing source interval")
                sl=slice(tape.first,tape.last)
                add(A[:,3,sl],E[:,3,sl],tape.data(i),transform(l,r,u,v,a,b))
                i+=1;a=b
        B.prepare(l,r,6,m.nodes);A=A.reshape(13,-1);E=E.reshape(13,-1)
        val=P@A;rad=abs(P)@E+pe@(abs(A)+E)+5e-18*(abs(P)@(abs(A)+E))+1e-270
        ref=B.samples[:,4:8,:355].reshape(13,-1)
        def norm(x):
            z=x.reshape(13,4,355);return np.asarray(np.max(z[:,:,0]+2*np.sum(z[:,:,1:],axis=-1),axis=0),float)*(1+1e-12)+1e-250
        peak=np.maximum(peak,norm(abs(val-ref)+rad+2e-18*(abs(val)+abs(ref))))
        mag=np.maximum(mag,norm(abs(val)+rad))
    print(json.dumps(dict(first=o.first,end=o.end,columnSampleError=peak.tolist(),columnSampleMaximum=mag.tolist(),basisValueDerivativeRelativeWeight=basis_prices(P,pe,m))),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","nodes"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("bank","low-border","high-border"):p.add_argument("--"+k,type=Path,action="append",required=True)
    for k in ("first","end"):p.add_argument("--"+k,type=int,required=True)
    run(p.parse_args())
