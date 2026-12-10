"""First-jet critical radii and simultaneous normal constraints on each actual nonmirror mouth."""
import sys,json,hashlib,itertools
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

def dot(a,b):
    return np.einsum('ij,ij->i',a,b)

def directions(n):
    k=np.arange(n)
    z=1-2*(k+.5)/n
    a=k*np.pi*(3-np.sqrt(5));r=np.sqrt(1-z*z)
    return np.vstack([np.eye(3),-np.eye(3),np.column_stack([r*np.cos(a),r*np.sin(a),z])])

def sign_margin(sig,B,eps,H,R0,S):
    # On the unit ball, every admissible normal must have a positive margin at the selected extrema.
    # Add the true separating condition and the outer approximation of the unit ball.
    A=np.vstack([np.c_[eps[:,None]*B,np.ones(4)],np.c_[H,np.zeros(len(H))],np.c_[S,np.zeros(len(S))]])
    b=np.r_[sig*eps,R0,np.ones(len(S))]
    opt=linprog([0,0,0,-1],A_ub=A,b_ub=b,bounds=[(-1,1)]*3+[(None,None)],method='highs')
    if opt.status==2:return -100.,None
    if not opt.success:raise ArithmeticError(opt.message)
    return float(-opt.fun),opt.x[:3]

class Circle:
    def __init__(self,z,stride,cfg):
        self.C=float(z['period']*z['J'])/(2*np.pi)
        self.q=float(z['period']*z['Jp'])/(2*np.pi)
        self.X,self.E,self.V,self.N=np.split(z['state'][::stride,4:],4,axis=1)
        self.n=len(self.X);self.cfg=cfg
        self.S=directions(156)
        self.near=np.arange(0,self.n,max(1,self.n//64))
        self.pair=np.array(list(itertools.combinations(range(4),2)))
    def check(self,P,full=False):
        C=self.C;q=self.q
        R=self.X-P
        sig=dot(R,self.N);alpha=dot(R,self.E);B=C*self.V-q*R
        i=np.flatnonzero((alpha<0)!=(np.roll(alpha,-1)<0))
        j=(i+1)%self.n
        rate=alpha[j]-alpha[i]
        t=-alpha[i]/rate
        g=sig[i]+(sig[j]-sig[i])*t
        D=B[i]+(B[j]-B[i])*t[:,None]
        mi=np.flatnonzero(rate>0);ma=np.flatnonzero(rate<0)
        assert len(mi)==len(ma)
        order=float(np.min(sig));d=-R[:,2]
        vertical=g-D[:,2]
        w=int(np.sum(np.sign(rate)*(vertical>0)))
        ranges=np.c_[ -C*alpha,sig-B[:,2]]
        angle=np.sum(np.arctan2(ranges[:,0]*np.roll(ranges[:,1],-1)-ranges[:,1]*np.roll(ranges[:,0],-1),
                      dot(ranges,np.roll(ranges,-1,axis=0))))/(2*np.pi)
        row=dict(P=P.tolist(),n=self.n,min_sigma=order,low=float(d.min()),minima=len(mi),axis_degree=w,
                 degree_integral=float(angle),smallest_axis_gap=float(np.min(abs(vertical),initial=np.inf)) if len(i) else None)
        if min(order,d.min())>0:
            v=ranges[:,0]/d;U=ranges[:,1]/sig
            row['energy']=float(.5*(v@np.roll(U,-1)-U@np.roll(v,-1)))
        if order<=0:row['gate']='support';return row
        if len(mi)<2:row['gate']='too few minima';return row
        if len(mi)>9:row['gate']='many alternations';return row
        eps=np.array([1.,1.,-1.,-1.])
        choices=np.array([a+b for a in itertools.combinations(mi,2) for b in itertools.combinations(ma,2)])
        quick=(g[choices]@eps+np.linalg.norm(np.einsum('j,ijk->ik',eps,D[choices]),axis=1))*.25
        row["best_equal"]=float(np.max(quick))
        if np.max(quick)<-1e-9:row['gate']='equal weights';return row
        if not full:
            row['gate']='screen survivor'
            return row
        k=self.near;r=self.cfg['r'];diam=self.cfg['diameter']
        # R = X-P. The two centers are X-rN and P-re.
        # Their separation is at most D-2r if the two interior balls are present.
        y=R[k]-r*self.N[k]
        H=np.vstack([R[k],y,-R[k]])
        R0=np.r_[np.zeros(len(k)),((diam-2*r)**2-r*r-dot(y,y))/(2*r),dot(R[k],R[k])/(2*r)]
        best=-1.e3;normal=None
        for p in choices[quick>=-1.e-9]:
            h,e=sign_margin(g[p],D[p],eps,H,R0,self.S)
            if h>best:best,normal=h,e
        row['linear_upper']=best
        row['gate']='normal relaxation' if best<-2.e-7 else 'open'
        if normal is not None:row['relaxed_normal']=normal.tolist()
        return row

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    for key,item in enumerate(cfg['sources']):
        path=Path(item['input']);assert hashlib.sha256(path.read_bytes()).hexdigest()==item['sha']
        z=np.load(path,allow_pickle=False);n=len(z['state'])
        points=np.array([[x,y,h] for h in cfg['heights'] for x in cfg['x'] for y in cfg['y']])
        special=np.array(cfg["special"])
        reports=[]
        for step in [n//4096,2,1]:
            loop=Circle(z,step,cfg)
            axis=[loop.check(np.array([0.,0.,h]),True) for h in cfg["heights"]]
            misc=[loop.check(P,True) for P in special]
            trials=[loop.check(P,step==1) for P in points] if step!=2 else []
            labels={t['gate'] for t in trials}
            counts={k:sum(t['gate']==k for t in trials) for k in labels}
            alive=[t for t in trials if t['gate'] in ('many alternations','open','screen survivor')]
            good=[t for t in trials if t['min_sigma']>0 and t['low']>0]
            energy=max(good,key=lambda t:t["energy"],default=None)
            gap=max((abs(t['degree_integral']-t['axis_degree']) for t in trials),default=0.)
            reports.append(dict(axis=axis,misc=misc,trials=trials))
            print("RAY_JET",json.dumps(dict(key=key,n=loop.n,counts=counts,open=len(alive),first=alive[:1],best=energy,
                    axis=axis if step==1 else [],misc=misc if step==1 else [],gap=gap)),flush=True)
        out=dest/f'charged-normals-{key}.json'
        out.write_text(json.dumps(reports))
        print("FULL_LIST",key,hashlib.sha256(out.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
