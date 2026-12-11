"""Physical horizontal support and both inverse material coordinates on the full reflected cap."""
from pathlib import Path
import sys,json,hashlib
from math import comb
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import piece,hits,solve,weighted,log
l=np.pi/2

def oval(cfg,t,a):
    p=cfg["power"];r=cfg["base"]
    M=cfg["gap"]/(np.prod([2*i/(2*i+1) for i in range(1,p+1)])-1/(2*p+1))
    rho={2*j:2*M*(-1.)**j*comb(2*p,p+j)/4**p for j in range(1,p+1)}
    for j,y in zip([4,8,12],[25,-168,143]):rho[j]+=cfg["motion"]*t*y/336
    C=r+M*comb(2*p,p)/4**p
    def D(i,origin):
        return (C if i==0 else 0.)+sum(j**i*v*np.cos(j*a+i*l)/(1 if origin else 1-j*j) for j,v in rho.items())
    alpha=a+sum(v*np.sin(j*a)/j for j,v in rho.items())/C
    return C,alpha,[D(i,False) for i in range(3)],[D(i,True) for i in range(3)]

def free(knots):
    return BSpline(np.r_[[0.]*5,knots,[1.]*5],np.eye(len(knots)+4)[:,3:-3],5)

class Body:
    def __init__(self,cfg,t,y,a):
        self.cfg=cfg;self.time=t
        self.n=n=len(y)*len(a)
        self.u=u=np.repeat(y,len(a));self.a=np.tile(a,len(y))
        h0=cfg["height"];P=cfg["pole"];length=cfg["length"];K=cfg["start_K"]
        C,alpha,h,rho=oval(cfg,t,a);self.C=C
        self.z=h0*np.sin(l*u);self.zu=l*h0*np.cos(l*u);self.zuu=-l*l*self.z
        self.spline=F=free(cfg["knots"])
        self.k=k=F(y).shape[1]
        m=cfg["modes"];self.total=k*(3*m+3)
        # Blocks are radial profile, shape, meridian coordinate, longitude.
        self.sizes=[k,k*(m+1),k*(m+1),k*m]
        def basis(j,i,block):
            order=np.arange(1,m+1) if block==3 else np.arange(m+1)
            z=2*order
            B=z[None,:]**i*np.cos(a[:,None]*z+i*l-(l if block==3 else 0.))
            return sp.kron(sp.csr_matrix(F(y,j)),sp.csr_matrix(B),format="csr")
        def product(x,b):return np.outer(x,b).ravel()
        def fade(j):
            v=cfg['fade']
            return np.exp(-v*y)*sum(comb(j,i)*(-v)**(j-i)*piece(y,2,i) for i in range(j+1))
        cols=[];offset=[]
        for j,i in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            q=product(piece(y,0,j),h[i])-K*(h0*l)**2*product(fade(j),rho[i])
            if not i:q+=np.repeat((-1)**j*P*l*piece(1.-y,1,j),len(a))
            offset.append(q);cols.append((1,basis(j,i,1)))
        for j,i in [(0,0),(1,0),(0,1)]:
            q=piece(1-y,0,j)*(-1)**j+(h0*l*piece(y,1,j)-P*l*piece(1-y,1,j)*(-1)**j)/length
            offset.append(np.repeat(q,len(a))*(i==0));cols.append((2,basis(j,i,2)))
        for j,i in [(1,0),(0,1)]:
            q=product(piece(y,0,j),alpha-a if not i else rho[0]/C-1)+(1 if i else 0.)
            offset.append(q);cols.append((3,basis(j,i,3)))
        self.fixed=np.stack(offset);self.ops=cols
    def profile(self,v,x,j=0):
        C=self.C;L=self.cfg['length'];K=self.cfg['start_K']
        return C*piece(v,0,j)-K*C*L*L*piece(v,2,j)+L*piece(1-v,1,j)*(-1)**j+self.spline(v,j)@x
    def evaluate(self,x,jac=False,info=False):
        cfg=self.cfg
        blocks=np.split(x,np.cumsum(self.sizes)[:-1])
        a=np.stack([M@blocks[j] for j,M in self.ops])+self.fixed
        v=a[6]
        if np.min(v)<=0 or np.max(v)>=1:raise ValueError("meridian chart")
        B=self.profile(v,blocks[0]);L=cfg["length"]
        dB=self.profile(v,blocks[0],1)
        H,Hu,Ha,Huu,Hua,Haa,v,vu,va,tu,ta=a
        rho=H+Haa
        if min(B.min(),rho.min())<1.e-9 or np.min(vu*ta-va*tu)<.01:raise ValueError("orientation")
        z=self.z;zu=self.zu;zuu=self.zuu
        w=np.hypot(zu,Hu);R=cfg["R"]
        c=zu/(rho*w)
        b=Hua/w
        tau=(Hu*zuu-Huu*zu)/w**3
        k12=-c*b;k22=tau+c*b*b
        p=L*va/rho;q=L*(vu-Hua*va/rho)/w
        r=B*ta/rho;s=B*(tu-Hua*ta/rho)/w
        G=p*p+r*r;E=q*q+s*s;F=p*q+r*s
        rad=np.sqrt(z*z+H*H+Ha*Ha)
        mid=(c+k22)/2;gap=np.hypot((c-k22)/2,k12)
        if info:
            def peak(x):
                i=int(np.argmax(x));return [float(x[i]),float(self.u[i]),float(self.a[i])]
            g=(G+E)/2;k=np.hypot(.5*(G-E),F)
            return dict(spec=peak(np.maximum(abs(1/(g+k)-1),abs(1/(g-k)-1))),
                focal=peak(R*(abs(mid)+gap)),nest=peak(R*abs(tau)),radius=peak(rad),
                orientation=float(np.min(vu*ta-va*tu)),horizontal=float(np.min(rho/np.cos(l*self.u))),
                chart=[float(B.min()),float(B.max())],sites=len(v))
        values=[];rows=[]
        def push(y,D,scale=1.):
            values.append(y)
            if not jac:return
            co=[None]*4
            for i,d in D.items():
                if i==11:
                    co[0]=weighted(sp.csr_matrix(self.spline(v)),d*scale)
                    Dv=d*dB
                    part=weighted(self.ops[6][1],Dv*scale)
                    co[2]=part if co[2] is None else co[2]+part
                else:
                    j,A=self.ops[i]
                    part=weighted(A,d*scale)
                    co[j]=part if co[j] is None else co[j]+part
            rows.append(sp.hstack([sp.csr_matrix((self.n,z)) if q0 is None else q0 for q0,z in zip(co,self.sizes)],format="csr"))
        def gram(u1,u2,u3,u4):
            ar=-(u1*p+u3*r)/rho+(u2*p+u4*r)*Hua/(w*rho)
            return {0:ar,5:ar,1:-(u2*q+u4*s)*Hu/w**2,4:-(u2*p+u4*r)/w,
                 7:u2*L/w,8:L*(u1-u2*Hua/w)/rho,9:u4*B/w,10:B*(u3-u4*Hua/w)/rho,
                 11:(u3*r+u4*s)/B}
        zero=0.*p
        price=cfg["metric"]
        push(price*(G-1),gram(2*p,zero,2*r,zero),price)
        push(price*(E-1),gram(zero,2*q,zero,2*s),price)
        push(price*np.sqrt(2)*F,gram(q,p,s,r),price*np.sqrt(2))
        def soft(z,h,eps):
            return eps*h*np.logaddexp(0.,z/eps),h*np.exp(-np.logaddexp(0.,-z/eps))
        if cfg["excess"]>0:
            angle=.5*np.arctan2(2*F,G-E)
            for sign in [1,-1]:
                m,n=np.cos(angle),np.sin(angle)
                if sign<0:m,n=-n,m
                f=p*m+q*n;g=r*m+s*n
                res,gain=soft(sign*(f*f+g*g-1)-cfg['limit'],cfg["excess"],cfg["eps"])
                push(res,gram(2*m*f,2*n*f,2*m*g,2*n*g),sign*gain)
        ang=.5*np.arctan2(2*k12,c-k22)
        def form(dc,db,dt):
            x=-dc*c/rho
            return {0:x,5:x,1:-(dc*c+db*b+3*dt*tau)*Hu/w**2+dt*zuu/w**3,3:-dt*zu/w**3,4:db/w}
        for sign in [1,-1]:
            m,n=np.cos(ang),np.sin(ang)
            if sign<0:m,n=-n,m
            a0=m-b*n
            res,gain=soft(sign*R*(mid+sign*gap)-cfg['focus'],cfg['bend'],.008)
            push(res,form(a0*a0,-2*c*n*a0,n*n),sign*R*gain)
            res,gain=soft(sign*R*tau-cfg["focus"],cfg["bend"],.008)
            push(res,form(zero,zero,1.+zero),sign*R*gain)
        res,gain=soft(rad-cfg["outer"],cfg["price"] if self.time==0 else 0.,cfg.get("radial_soft",.002))
        push(res,{0:H/rad,2:Ha/rad},gain)
        if jac:
            M=sp.vstack(rows,format="csr");M.eliminate_zeros()
            return np.concatenate(values),M
        return np.concatenate(values)

class Coupled:
    def __init__(self,cfg,times,y,a):
        self.objs=[Body(cfg,t,y,a) for t in times]
        self.n=sum(q.n for q in self.objs)
        self.k=self.objs[0].k
        self.d=self.objs[0].total-self.k
        self.total=self.k+len(times)*self.d
    def split(self,x):
        fields=x[self.k:].reshape(-1,self.d)
        return [np.r_[x[:self.k],u] for u in fields]
    def evaluate(self,x,jac=False,info=False):
        data=[o.evaluate(u,jac,info) for u,o in zip(self.split(x),self.objs)]
        if info:return [[a['spec'][0],a['focal'][0],a['nest'][0],a['radius'][0]] for a in data]
        if not jac:return np.concatenate(data)
        left=sp.vstack([h[:,:self.k] for _,h in data],format="csr")
        right=sp.block_diag([h[:,self.k:] for _,h in data],format="csr")
        return np.concatenate([v for v,_ in data]),sp.hstack([left,right],format="csr")

def test(cfg,t,x):
    y=hits(np.array(cfg['knots']),np.linspace(.016,.988,13))
    y=np.unique(np.r_[y,.000005,.0001,.001,.99999])
    a=np.linspace(0,l,191)
    result=[]
    for yy in np.array_split(y,19):result.append(Body(cfg,t,yy,a).evaluate(x,info=True))
    return {k:max([h[k] for h in result]) if k in ['spec','focal','nest','radius'] else
           sum(h[k] for h in result) if k=="sites" else min(h[k] for h in result) for k in result[0] if k!='chart'}

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    X=None;rows=[]
    for j,level in enumerate(cfg["schedule"]):
        cfg.update(level)
        times=cfg["times"]
        y=hits(np.array(cfg["knots"]),cfg["off"])
        y=np.unique(np.r_[y,cfg["ys"]])
        a=np.unique(np.r_[0.,l,l*(np.arange(cfg['angles'])+cfg['shift'])/cfg['angles'],cfg["xs"]])
        obj=Coupled(cfg,times,y,a)
        if X is None:X=np.zeros(obj.total)
        if len(X)!=obj.total:X=np.r_[X[:obj.k],np.tile(X[obj.k:],len(times))]
        log("SUPPORT_START",stage=j,initial=obj.evaluate(X,info=True),sites=obj.n)
        X=solve(obj,X,cfg)
        fields=obj.split(X)
        f=dest/f"sections-{j}.npz"
        np.savez_compressed(f,X=X,k=obj.k,times=times,knots=cfg["knots"],modes=cfg["modes"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        checks={}
        for t,v in zip(times,fields):
            b=test(cfg,t,v);checks[str(t)]=b
            for name in ['spec','focal','nest','radius']:
                _,p,q=b[name];cfg["ys"].append(p);cfg["xs"].append(q)
        if len(fields)==2:
            for t in (.25,.5,.75):
                checks[str(t)]=test(cfg,t,(1-t)*fields[0]+t*fields[1])
        row=dict(stage=j,sha=sha,checks=checks)
        rows.append(row)
        log("HORIZONTAL_SECTIONS",**row)
        (dest/'section-data.json').write_text(json.dumps(rows))
if __name__=="__main__":main()
