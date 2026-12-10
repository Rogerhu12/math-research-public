"""Two connection equations on one Cartesian sphere with an exact swept sector."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
import json,sys,hashlib
import r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives as seat
from r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives import both,disk,Smooth,Rim,W,log,piece,weighted,norm,solve
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import proj

class Chart(seat.Grid):
    def __init__(self,rim,cfg,y,ix,jac):
        super().__init__(rim,cfg,y,ix,jac)
        R=rim;L=cfg['scale'];a=R.a
        s=L*y;t=np.clip((s-cfg['depth'])/cfg['exit'],0.,1.)
        h=piece(t,0);dh=piece(t,0,1)*(L/cfg['exit'])
        r=np.array(cfg['knots'])
        S=BSpline(np.r_[[0.]*5,r,[1.]*5],np.eye(len(r)+4)[:,3:-3],5)
        j=lambda d:W*(R.C*piece(y,0,d)+R.q*L*piece(y,1,d)-
            R.C*cfg['start_K']*L**2*piece(y,2,d)+(-1.)**d*L*piece(1.-y,1,d))
        target=R.j*(1.+R.turn*np.sin(a*s)/a+R.curve*(np.cos(a*s)-1)/a)
        dt=R.j*L*(R.turn*np.cos(a*s)-R.curve*np.sin(a*s))
        self.dJ0=j(1)*(1-h)+dh*(target-j(0))+h*dt
        self.dB=(1.-h[:,None])*S(y,1)-dh[:,None]*S(y)
        self.db=sp.csr_matrix(self.dB.repeat(len(ix),axis=0))

    def connection(self,x,jac=False,info=False):
        jets,J,D=self.jets(x)
        X,X1,X2,A,B,C=jets
        e=norm(X1);T=X1/e[:,None]
        b=proj(X2,T);Y=X2-b[:,None]*T
        v=norm(Y);V=Y/v[:,None];N=np.cross(T,V)
        q=(self.dJ0+self.dB@x[3:3+self.k]).repeat(len(self.ix))/D
        vals=[];mats=[];report={}
        for H,key,p,h in [(A,'angular',3,q),(B,'mixed',4,np.zeros_like(q))]:
            c=-proj(H,V)/e;g=c-h
            if info:
                i=abs(g).argmax();a0,b0=divmod(i,len(self.ix))
                report[key]=[float(g[i]),float(self.y[a0]),float(8.*self.ix[b0]/self.rim.n),float(h[i])]
                report[key+'_rms']=float(np.mean(g*g)**.5)
                continue
            weight=self.cfg['connection'][p-3]
            vals.append(weight*g)
            if jac:
                wn=proj(N,H)/(v*e)
                dx=(proj(T,H)/e**2)[:,None]*V+(b*wn/e)[:,None]*N-(c/e)[:,None]*T
                dy=-wn[:,None]*N
                M=self.assemble({1:dx,2:dy,p:-V/e[:,None]},None,h/D if p==3 else None)
                if p==3:
                    M=M-sp.hstack([sp.csr_matrix((self.n,3)),weighted(self.db,1/D),
                       sp.csr_matrix((self.n,self.total-3-self.k))],format="csr")
                mats.append(M*weight)
        if info:return report
        if jac:return np.concatenate(vals),sp.vstack(mats,format="csr")
        return np.concatenate(vals)
    def evaluate(self,x,jac=False,info=False,points=False):
        z=super().evaluate(x,jac,info,points)
        if points:return z
        q=self.connection(x,jac,info)
        if info:return dict(z,**q)
        if jac:
            M=sp.vstack([z[1],q[1]],format='csr');M.eliminate_zeros()
            return np.r_[z[0],q[0]],M
        return np.r_[z,q]

def inspect(r,x):
    # Offset angular samples in the interior, with both ends present.
    cfg=r.cfg;n=r.n
    t=np.array(cfg["knots"])
    yy=disk.hits(t,[.063,.24,.423,.681,.818,.934])
    result=[]
    for a,y in enumerate(np.array_split(yy,14)):
        ix=np.unique(np.r_[0,n//4,np.arange((5*a+1)%8,n//4,8)])
        o=Chart(r,cfg,y,ix,False)
        result.append(o.connection(x,info=True))
    return {k:max([u[k] for u in result],key=lambda t:abs(t[0]) if isinstance(t,list) else t) for k in result[0]}

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    item=cfg['sources'][0]
    assert hashlib.sha256(Path(item['input']).read_bytes()).hexdigest()==item['sha']
    data=np.load(item['input'],allow_pickle=False)
    assert np.array_equal(data['knots'],cfg['knots']) and int(data['na'])==cfg['na']
    if "tilt" in data:
        x=data['x'];Smooth.current=float(data['tilt'])
    else:
        x=data['x'][:-1];Smooth.current=float(data['x'][-1])
    disk.Source=Smooth
    both.Grid=Chart
    rims=[Rim(dict(s,**{k:v for k,v in cfg.items() if k!='profiles'})) for s in cfg["profiles"]]
    rows=[]
    for k,st in enumerate(cfg['schedule']):
        cfg.update(st)
        for r in rims:r.cfg.update(st)
        obj=both.Joint(rims,cfg)
        assert obj.cut*2==len(x)
        pair=np.split(x,[obj.cut])
        log("CONNECTION_INIT",stage=k,before=obj.evaluate(x,info=True),
            connection=[u.connection(v,info=True) for u,v in zip(obj.objs,pair)])
        if cfg['steps']:x=solve(obj,x,cfg)
        pair=np.split(x,[obj.cut]);del obj
        file=dest/f'intrinsic-transport-{k}.npz'
        np.savez_compressed(file,x=x,tilt=Smooth.current,na=cfg["na"],knots=cfg["knots"])
        sha=hashlib.sha256(file.read_bytes()).hexdigest()
        log("TRANSPORT_SHA",stage=k,sha=sha)
        fine=[]
        disk.Grid=seat.Grid
        for r,z in zip(rims,pair):
            row=disk.check(r,r.cfg,z)
            row['transport']=inspect(r,z)
            for key in ["spec","focal"]:
                _,v,t,_=row[key]
                cfg["ys"].append(v);cfg["xs"].append(t)
            fine.append(row)
        result=dict(stage=k,north=fine[0],south=fine[1],parts=both.measure(rims,pair,cfg),sha=sha)
        rows.append(result)
        (dest/'transport.json').write_text(json.dumps(rows))
        log("BOTH_LIDS",**result)
if __name__=='__main__':main()
