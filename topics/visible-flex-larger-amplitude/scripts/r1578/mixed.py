"""Full mirror-Neumann test on the returned Hermite (2,5) physical profiles.
The source artifact is never regenerated. A C2 tangent-angle interpolant
defines this particular physical metric, including the .12 vertical cylinder.
"""
import json
import os
import zipfile
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline,CubicHermiteSpline
from scipy.linalg import lstsq
from scipy.optimize import brentq,least_squares
from mirror import Grid,radial,geom,PI

GL,GW=np.polynomial.legendre.leggauss(12)
def original():
    folder=Path("parent")
    with zipfile.ZipFile("parent.zip") as f:f.extractall(folder)
    records=json.loads(next(folder.rglob("records.json")).read_text())
    entry=next(z for z in records if (z["height"],z["width"],z["ease"])==(.45,1.25,.06))
    root=min(entry["roots"],key=lambda z:abs(z["T"]-.5689275299708749))
    ind=int(np.searchsorted(np.linspace(.34,1.03,32),root["T"])-1)
    name=f"sphere_0.45_1.25_0.06_{ind}.npz"
    d=np.load(next(folder.rglob(name)))
    r,z,p,c,k,a,f=(d[j] for j in ("R","Z","P","C","kmer","a","f"))
    cylinder=.12*r[-1]
    ell=np.r_[0.,np.cumsum(np.hypot(np.diff(r),np.diff(z)))]
    ss=np.r_[ell,ell[-1]+cylinder]
    angle=np.r_[np.arctan2(c,p),PI/2];km=np.r_[k,0.]
    keep=np.r_[True,np.diff(ss)>2e-12]
    ss=ss[keep]; th=CubicHermiteSpline(ss,angle[keep],km[keep])
    def part(l,h):
        u=l[:,None]+(h-l)[:,None]*(1+GL)/2
        return (h-l)[:,None]*np.column_stack((np.cos(th(u))@GW,np.sin(th(u))@GW))/2
    origins=np.vstack(([0.,0.],np.cumsum(part(ss[:-1],ss[1:]),axis=0)))
    L=ss[-1];scale=L/(PI/2);H=origins[-1,1]
    def rz(u):
        s=np.clip(L-scale*u,0,L);idx=np.clip(np.searchsorted(ss,s,side="right")-1,0,len(ss)-2)
        return origins[idx]+part(ss[idx],s),s
    def curves(stretch):
        def coord(j):
            def value(u,nu=0):
                A,s=rz(np.atleast_1d(u));t=th(s);v=th(s,1)
                if j==0:
                    return [A[:,0],-scale*np.cos(t),-scale**2*np.sin(t)*v][nu]
                return stretch*np.array([H-A[:,1],scale*np.sin(t),-scale**2*np.cos(t)*v])[nu]
            return value
        return coord(0),coord(1)
    # The two reported fields are interpolated only as trial directions.
    # The actual PDE and all metric derivatives use the tangent-angle curve.
    Znew=origins[:,1]-H
    h=[]
    rr=origins[:,0]
    for i in range(2):
        fa=np.r_[a[i],a[i,-1]][keep]
        ff=np.r_[f[i],0.][keep]
        val=rr*fa+Znew*ff
        uu=(L-ss[::-1])/scale
        h.append(CubicSpline(uu,val[::-1],bc_type=((1,0.),(1,0.))))
    return curves,h,dict(T=root["T"],cone=root["cone"],source=name,
              cylinder=.12,knots=len(ss),physicalHalfArc=L,
              physicalH=H,maxNodeCartesianDifference=float(np.max(
                np.hypot(rr-np.r_[r,r[-1]][keep],origins[:,1]-np.r_[z,z[-1]+cylinder][keep]))))

class MixedGrid(Grid):
    def __init__(self,curves,h,nr,nq,degree,kmax,shift,screen=False):
        # Add a second radial distribution for the small polar enclosures.
        j=(np.arange(nr)+shift)/nr
        self.u=np.sort(np.r_[j*PI/2,(1-(1-j)**2)*PI/2])
        self.q=(np.arange(nq)+shift/3)*2*PI/nq
        self.shape=(len(self.u),nq)
        r,z,v,vu,p,c,km,sup,hd=geom(curves,self.u)
        self.rad=r;self.z=z;self.v=v;self.sup=sup;self.hd=hd
        self.K=(km*c/r)[:,None];self.mer=(sup*km)[:,None];self.lat=(sup*c/r)[:,None]
        self.weight=1+abs(self.mer)+abs(self.lat)+abs(self.K)*sup[:,None]**2
        self.columns=[];self.ids=[];self.QQ=self.q
        def make(k,raw):
            f,df,ddf=raw; fs=df/v; fss=(ddf-fs*vu)/v**2
            co=np.cos(k*self.q)[None,:];si=np.sin(k*self.q)[None,:]
            return np.stack((f[:,None]*co,fs[:,None]*co,(-k*f/r)[:,None]*si,
               fss[:,None]*co,(-k*k*f/r**2+p*fs/r)[:,None]*co,
               (-k*(fs-p*f/r)/r)[:,None]*si))
        for k in ([0,3,4,7,10] if screen else range(kmax+1)):
            for i in range(degree+1):
                raw=radial(self.u,k,i)
                if not screen and k in (1,2):
                    # Fix horizontal origin and material second harmonic at waist.
                    x=np.sin(self.u);t=np.cos(self.u);f,df,ddf=raw
                    raw=(f*x*x,df*x*x+2*x*t*f,ddf*x*x+4*x*t*df+2*(t*t-x*x)*f)
                self.columns.append(make(k,raw));self.ids.append((k,i))
        self.A=np.stack(self.columns,axis=-1)
        self.linA=np.moveaxis(np.array([self.linear(y) for y in self.columns]),0,-1)
        self.modes=[make(k,tuple(f(self.u,o) for o in (0,1,2)))/abs(float(f(0.)))
                    for k,f in zip((2,5),h)]
    def seth(self,b):
        self.h=self.modes[0]+b*self.modes[1]
    def moments(self):
        mat=(self.linA/self.weight[:,:,None]).reshape(-1,len(self.ids))
        out=[]
        density=(self.rad*self.v/self.sup**3)[:,None]
        for y in (self.modes[0],self.modes[1],self.modes[0]+self.modes[1]):
            g=-self.quad(y,y)
            w=lstsq(mat,(g/self.weight).ravel(),cond=2e-12)[0]
            zz=(self.A.reshape(-1,len(w))@w).reshape(y.shape)
            source=2*self.quad(y,zz)
            qr=[float(np.trapezoid(np.mean(v[0]*source*density,axis=1),self.u))
                for v in self.modes]
            out.append((qr,float(np.max(abs((self.linear(zz)-g)/self.weight)))))
        M=np.array([[out[0][0][0],out[2][0][0]-out[0][0][0]],
                    [out[2][0][1]-out[1][0][1],out[1][0][1]]])
        return M,[v[1] for v in out],[
            float(np.max(abs(self.linear(v)/self.weight))) for v in self.modes]

def main():
    mode=os.environ["SCIENCE_INPUT"]
    curves,h,ident=original()
    fine=mode=="mixed-resolved"
    deg=13 if fine else 8
    screen={}
    def get(s):
        if s in screen:return screen[s]
        g=MixedGrid(curves(s),h,63,35,deg,10,.43,True)
        M,errors,first=g.moments()
        den=float(M[:,1]@M[:,1]);bsq=float(-(M[:,0]@M[:,1])/den) if den else 0.
        u=np.linspace(1e-6,PI/2-1e-6,9000)
        r,z,v,vu,p,c,k,sup,_=geom(curves(s),u)
        D=2*np.max(np.hypot(r,z)); C=max(np.max(abs(k)),np.max(abs(c/r)))
        item=dict(stretch=float(s),det=float(np.linalg.det(M)),matrix=M.tolist(),
                  bsq=bsq,cubicMismatch=float(np.linalg.norm(M[:,0]+max(bsq,0)*M[:,1])),
                  second=errors,first=first,CD=float(C*D),D=float(D),minSupport=float(sup.min()))
        screen[s]=item
        return item
    samples=[get(float(x)) for x in np.linspace(.55,1.65,9)]
    roots=[]
    for a,b in zip(samples,samples[1:]):
        if a["det"]*b["det"]<0:
            s=brentq(lambda x:get(float(x))["det"],a["stretch"],b["stretch"],xtol=2e-7)
            roots.append(get(float(s)))
    cand=[v for v in roots+samples if .001<v["bsq"]<9 and v["CD"]<10] or [
           v for v in samples if v["CD"]<10] or samples
    chosen=min(cand,key=lambda v:v["cubicMismatch"])
    b=np.sqrt(np.clip(chosen["bsq"],.0025,4.))
    coord=curves(chosen["stretch"])
    train=MixedGrid(coord,h,47 if fine else 32,37 if fine else 29,deg,10 if fine else 7,.5)
    held=[MixedGrid(coord,h,69,51,deg,10 if fine else 7,.18),
          MixedGrid(coord,h,80,59,deg,10 if fine else 7,.81)]
    for gr in [train]+held:gr.seth(b)
    ans=dict(mode=mode,physical=ident,screen=samples,roots=roots,selected=chosen,b=float(b),
             basis=train.ids,stages=[])
    print("MIXED_SELECTED",json.dumps(dict(physical=ident,selected=chosen,b=b,
            rootCount=len(roots))),flush=True)
    prev=np.zeros(len(train.ids))
    span=chosen["D"]**2
    for t in (.0001,.001,.01,.03,.07,.12):
        amp=t*span
        fit=least_squares(lambda w:train.rows(amp,w),prev,jac=lambda w:train.jac(amp,w),
                          max_nfev=24,gtol=1e-10,ftol=1e-10,xtol=1e-10)
        prev=fit.x
        row=dict(t=t,amplitude=amp,status=int(fit.status),nfev=int(fit.nfev),
            train=train.audit(amp,prev),held=[q.audit(amp,prev) for q in held],coeff=prev.tolist())
        ans["stages"].append(row)
        Path("mixed-return.json").write_text(json.dumps(ans,allow_nan=False)+"\n")
        print("MIXED_STAGE",t,row["held"],flush=True)
if __name__=="__main__":main()
