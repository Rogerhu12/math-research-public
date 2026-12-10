"""Select short rational adjoints from the already completed true-period conic budget."""
from pathlib import Path
import json,hashlib
import numpy as np
from scipy.integrate import cumulative_simpson
from weak import WeakSupport,profile,SCALES,J
from cap import mother


def physical_chart(k):
    state,pieces=mother(.42,.006,J,600)
    r0,ry,aa,ap,hh,hp=state
    xe=-ry/(r0*np.sqrt(J));w0=np.arctanh(xe)
    R=r0/np.sqrt(1-xe**2);H=1/(k*np.sqrt(J)*(1-xe**2))
    blocks=[];off=0
    for y,r,ry,aa,ap,hh,hp,Q in pieces[1:]:
        tau=cumulative_simpson(np.hypot(1,k*ry)/(k*r),x=y,initial=0.)+off
        blocks.append((y-.105,tau));off=tau[-1]
    w=np.linspace(w0,11.,6000)
    speed=np.hypot(np.tanh(w),H/R/np.cosh(w))
    tau=cumulative_simpson(speed,x=w,initial=0.)+off
    blocks.append((.426+w-w0,tau))
    return np.concatenate([np.array(v)[:,1 if i else 0:] for i,v in enumerate(blocks)],axis=1)


def main():
    data=Path("previous/conic.json").read_bytes()
    expected="c90b25104d5010af24c423a898cc1ae2a5af25a229e1c7cb61da8e91d6f4e94f"
    assert hashlib.sha256(data).hexdigest()==expected
    old=json.loads(data)
    fixed=SCALES["matched"]
    chart,base_tau=physical_chart(fixed)
    record=[]
    for row in old["rows"]:
        nodes=np.rint(1e7*np.interp(row["nodes"],base_tau,chart)).astype(int)
        ph=np.vstack([row["phi"],np.zeros(len(row["phi"][0]))])
        ps=np.vstack([row["psi"],np.zeros(len(row["psi"][0]))])
        for count in (2,3,4,5,6):
            if count>ph.shape[1]:continue
            for digits in (3,5):
                fac=10**digits
                p=np.rint(ph[:,:count]*fac).astype(int);s=np.rint(ps[:,:count]*fac).astype(int)
                # Repeat rows have the same test values through the interval.
                # A zero far tail can therefore be dropped as exact zero.
                stop=len(nodes)
                while stop>2 and not np.any(p[stop-2:stop]) and not np.any(s[stop-2:stop]):stop-=1
                item=dict(origin=row["level"],scale=fac,chart_scale=10**7,chart=nodes[:stop].tolist(),
                          moments=list(range(0,2*count,2)),phi=p[:stop].tolist(),psi=s[:stop].tolist())
                vals=[]
                for name,k in SCALES.items():
                    mesh,base=physical_chart(k); tau=np.interp(nodes[:stop]/1e7,mesh,base)
                    model,cuts,D=profile(k)
                    # Integrate the actual chart-linear rational test. Within
                    # each chart interval the radial derivative is exact in
                    # that chart, with dr/dtau evaluated from analytic data.
                    ang=2*np.pi*(np.arange(730)+.3)/730
                    j=2*np.arange(count);co=np.cos(j[:,None]*ang);si=np.sin(j[:,None]*ang)
                    from numpy.polynomial.legendre import leggauss
                    z,ww=leggauss(32)
                    upper=0.
                    for i,(lo,hi) in enumerate(zip(nodes[:stop-1]/1e7,nodes[1:stop]/1e7)):
                        points=(hi+lo)/2+(hi-lo)*z/2; t=np.interp(points,mesh,base)
                        r,gp,K,l,n=np.moveaxis(model(t),-1,0)
                        pchip=np.gradient(base,mesh)
                        rate=np.interp(points,mesh,pchip)
                        u=((1-z[:,None])*p[i]+(1+z[:,None])*p[i+1])/(2*fac)
                        v=((1-z[:,None])*s[i]+(1+z[:,None])*s[i+1])/(2*fac)
                        ut=((p[i+1]-p[i])/(fac*(hi-lo)))@co/rate[:,None]
                        vt=((s[i+1]-s[i])/(fac*(hi-lo)))@si/rate[:,None]
                        pq=(-j*u)@si;sq=(j*v)@co
                        a=sq-ut-2*gp[:,None]*(u@co)
                        b=sq+ut;c=pq-vt;leng=np.hypot(b,c)
                        C=3.64;A=((C+K/C)/2)[:,None];B=((C-K/C)/2)[:,None]
                        mask=(K[:,None]>0)&(-a*B>leng*A)
                        out=np.where(K[:,None]<=0,A*abs(a)+B*leng,
                                     np.where(mask,-np.sqrt(np.maximum(0,K))[:,None]*
                                              np.sqrt(np.maximum(0,a*a-leng*leng)),A*a+B*leng))
                        upper+=np.sum(ww*r*r*rate*np.mean(out,axis=1))*(hi-lo)/2
                    from weak import reference_moments
                    norm=(p[0]/fac)@reference_moments(j,1)
                    vals.append([name,upper,norm,upper-norm])
                item["audit"]=vals;record.append(item)
                print("RATIONAL_WEAK",row["level"],count,digits,stop,[(v[0],v[-1]) for v in vals],flush=True)
    valid=[r for r in record if max(x[-1] for x in r["audit"])<-.055]
    ranking=lambda r:(len(json.dumps(r)),max(x[-1] for x in r["audit"]))
    if not valid:valid=sorted(record,key=lambda r:max(x[-1] for x in r["audit"]))[:1]
    chosen=min(valid,key=ranking)
    Path("test.json").write_text(json.dumps(chosen,separators=(",",":"))+"\n")
    print("RATIONAL_ADJOINT",json.dumps(chosen,separators=(",",":")),flush=True)


if __name__=="__main__":main()
