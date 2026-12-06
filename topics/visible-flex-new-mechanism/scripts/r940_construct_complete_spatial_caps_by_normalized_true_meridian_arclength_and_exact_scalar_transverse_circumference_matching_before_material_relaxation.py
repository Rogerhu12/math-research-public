"""A positive round core with physical meridian clocks, whole-latitude size roots and angular arclength registration."""
import json,sys,time
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.optimize import linprog,brentq
from scipy.special import roots_legendre
from numpy.polynomial import Polynomial as P
import r940_join_the_shallow_positive_spherical_cap_to_every_point_of_the_original_helical_rim_by_a_single_positive_radial_graph_guided_by_both_actual_mirror_rails as rail
app=rail.app;J=rail.J
S=2.;alpha=.26;r=.991;bw=.008;K=1/.997
ge=alpha-np.pi/2;Z=app.native.disk.HEIGHT;step=rail.step;prim=rail.prim;v=P([0,1]);capclock=step.integ()
def phase_parts(a,b):
    d=b-a;k=np.clip(d/bw,-K,K);cr=max(0,abs(d)/K-bw)
    p=[(bw,P([a])+k*bw*prim),(cr,P([a+k*bw/2])+k*cr*v),(bw,P([b-k*bw/2])+k*bw*(v-prim))]
    return [(w,t) for w,t in p if w>0]
class TrueRail:
    def __init__(self,rim,p,length,data):
        self.length=length
        w=rim.jet([app.W],[p*np.pi/2])[:,0];er=np.array([0.,p,1-p])
        self.start=np.array([w[0,0],(w[0]-[0,0,Z])@er]);g=np.arctan2(w[1]@er,w[1,0]);self.first=np.array([np.cos(g),np.sin(g)])
        lam,c,a,b,guide=data;self.c=c
        self.target=np.array([c+S*np.cos(alpha),S*np.sin(alpha)])
        heads=[g,a,(a+b)/2,b,ge+bw/(2*S)];D=np.array([[1,np.cos(x),np.sin(x)] for x in heads]).T
        turns=[phase_parts(x,y) for x,y in zip(heads,heads[1:])]+[[(bw,P([heads[-1]])-bw/S*prim)]]
        dis=[];mi=[];T=0
        for ag,group in zip(heads,turns):
            z=np.zeros(2);lowest=-r*np.cos(ag)
            for du,ang in group:
                vv=np.linspace(0,1,61);corn=rail.arc(du,ang,vv)
                lowest=min(lowest,np.min(z[1]+corn[:,1]-r*np.cos(ang(vv))));z+=corn[-1];T+=du
            dis.append(z);mi.append(lowest-.001)
        bh=np.r_[length-T,self.target-self.start-np.sum(dis,axis=0)]
        H=np.tril(np.broadcast_to(D[2],(5,5)));c0=self.start[1]+np.r_[0,np.cumsum(np.array(dis)[:-1,1])]+mi
        fit=linprog([0,0,0,0,0,-1],A_eq=np.column_stack((D,np.zeros(3))),b_eq=bh,A_ub=np.column_stack((-np.row_stack((np.eye(5),H)),np.ones(10))),b_ub=np.r_[np.zeros(5),c0],bounds=[(None,None)]*6,method='highs')
        if not fit.success or fit.x[-1]<=0:raise ValueError(('meridian endpoint LP',lam,p,fit.message))
        du=fit.x[:5];self.durations=du;self.parts=[]
        for j,group in enumerate(turns):
            self.parts.extend([(du[j],P([heads[j]])),*group])
        self.times=np.r_[0,np.cumsum([q[0] for q in self.parts])];self.xy=[self.start.copy()]
        for t,h in self.parts:self.xy.append(self.xy[-1]+rail.arc(t,h,1))
        self.xy=np.array(self.xy);assert np.max(abs(self.xy[-1]-self.target))<5e-11
        # Integrate a strictly positive polynomial speed. Its physical endpoint
        # speeds are 1 and S*alpha; both endpoint speed derivatives vanish.
        ae=1/length;be=S*alpha/length
        self.clock=(P([ae])+(be-ae)*step+30*(1-(ae+be)/2)*v**2*(1-v)**2).integ()*length
    def values(self,t):
        l=t.poly(self.clock);rr=np.clip(l.v[0],0,self.length);idx=np.minimum(len(self.parts)-1,np.searchsorted(self.times[1:],rr,side='right'))
        X=np.empty((2,3,len(rr)))
        for j in np.unique(idx):
            z=idx==j;du,h=self.parts[j];t0=np.clip((rr[z]-self.times[j])/du,0,1)
            pos=self.xy[j]+rail.arc(du,h,t0);g=h(t0);k=h.deriv()(t0)/du
            az=np.column_stack((np.cos(g),np.sin(g)));n=np.column_stack((-np.sin(g),np.cos(g)))
            X[:,0,z]=pos.T;X[:,1,z]=az.T;X[:,2,z]=(k[:,None]*n).T
        return [l.fn(*row) for row in X]
class World:
    def __init__(self,lam,cfg):
        self.rim=app.Rim(lam);self.chart=rail.Chart(self.rim)
        self.rails=[TrueRail(self.rim,p,cfg['lengths'][p],next(v for v in cfg['paths'][p] if v[0]==lam)) for p in range(2)]
        self.c=self.rails[0].c;self.lam=lam
    def jet(self,t,b):
        t,b=np.broadcast_arrays(np.asarray(t),np.asarray(b));q=t.ravel();b=b.ravel()
        u=J.param(q,1);B=J.param(b,2);sn=B.sin();co=B.cos();p=sn*sn
        if np.all(q>=1):
            a=(2-u)*alpha;x=a.cos()*S+self.c;R=a.sin()*S
        else:
            if np.any(q>=1):raise ValueError('use one material latitude per call')
            z=[rr.values(u) for rr in self.rails];join=lambda a,v:a+p*(v-a)
            x,R=[join(z[0][i],z[1][i]) for i in range(2)]
            # The signed extension of the exact native cylinder chart agrees
            # with the linear incoming mirror segments everywhere on both axes.
            eps=.043;vv=np.tanh(q/eps);pu=u.fn(eps*vv,1-vv*vv,-2*vv*(1-vv*vv)/eps)
            correction=[J.param(np.zeros(len(q)),0) for _ in range(2)]
            for j,wt in ((1,6),(2,-8),(3,3)):
                foot=app.W-j*pu;oldx,oldlog,_=self.chart.state(foot,B);old=[oldx,oldlog.exp()]
                for i in range(2):
                    lin=join(*[rr.start[i]-j*rr.first[i]*pu for rr in self.rails])
                    correction[i]=correction[i]+wt*(old[i]-lin)
            taper=1-u.poly(step);x=x+taper*correction[0];R=R+taper*correction[1]
        return np.stack((x.v,(R*sn).v,(R*co+Z).v),axis=-1)
def derivatives(w):
    T=w[2];lu=w[4];speed=np.linalg.norm(T,axis=1);unit=T/speed[:,None]
    if np.min(speed)<1e-8:raise ValueError('singular physical angular curve')
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    vu=dot(unit,lu);vb=dot(unit,w[5])
    ut=(w[5]-vb[:,None]*unit)/speed[:,None]
    local=(dot(lu,lu)-vu**2)/speed-dot(ut,w[3])
    bound=dot(unit,w[3])
    return np.column_stack((speed,vu,local)),bound,vb
def scale(w,a,ap=0.,app=0.):
    z=w.copy();y=w.copy();y[0,:,2]-=Z
    z[:,:,1:]=a*y[:,:,1:];z[0,:,2]+=Z
    z[1,:,1:]+=ap*y[0,:,1:];z[3,:,1:]+=2*ap*y[1,:,1:]+app*y[0,:,1:];z[4,:,1:]+=ap*y[2,:,1:]
    return z
def integrate(w,gweights):
    v,_,_=derivatives(w)
    return gweights@v
def solve(w,gweights,target):
    tang=w[2];aa=tang[:,0]**2;bb=np.sum(tang[:,1:]**2,axis=1)
    L=lambda a:gweights@np.sqrt(aa+a*a*bb)
    hi=1.
    while L(hi)<target[0]:hi*=2
    if not L(0)<target[0]:raise ValueError(('perimeter-below-axis-variation',float(L(0)),float(target[0])))
    a=brentq(lambda v:L(v)-target[0],0.,hi+1e-10,xtol=3e-14)
    z=scale(w,a);d,_,_=derivatives(z);sp=d[:,0];vs=d[:,1]
    La=gweights@(a*bb/sp);Laa=gweights@(bb*aa/sp**3)
    vub=np.sum(w[4,:,1:]*tang[:,1:],axis=1)
    Lau=gweights@(2*a*vub/sp-a*bb*vs/sp**2)
    now=gweights@d;ap=(target[1]-now[1])/La
    app=(target[2]-now[2]-2*ap*Lau-ap**2*Laa)/La
    return (a,ap,app)
class Mark:
    def __init__(self,world,t,edges,b,w,wg,pars):
        self.world,self.t,self.edges,self.b,self.pars=world,t,edges,b,pars
        self.n=len(edges)-1;values,_,_=derivatives(scale(w,*pars));m=len(b)//self.n;dv=2*np.pi/self.n
        increments=(values.reshape(self.n,m,3)*wg.reshape(self.n,m,1)).sum(axis=1)
        self.cum=np.row_stack((np.zeros(3),np.cumsum(increments,axis=0)));self.L=self.cum[-1]
        z=scale(world.jet(np.array([t]),np.array([0.])),*pars);self.B0=derivatives(z)[1][0]
    def points(self,theta):
        f=theta/(2*np.pi);target=f*self.L[0];j=np.clip(np.searchsorted(self.cum[:,0],target,side='right')-1,0,self.n-1)
        left=self.edges[j];right=self.edges[j+1];beta=left+(right-left)*(target-self.cum[j,0])/(self.cum[j+1,0]-self.cum[j,0])
        q,h=roots_legendre(4);q=(q+1)/2;h/=2
        for step in range(5):
            pts=left[:,None]+(beta-left)[:,None]*q;zz=scale(self.world.jet(np.full(pts.size,self.t),pts.ravel()),*self.pars)
            y,_,_=derivatives(zz);partial=(y.reshape(len(j),-1,3)*h[None,:,None]).sum(axis=1)*(beta-left)[:,None]+self.cum[j]
            w=scale(self.world.jet(np.full(len(j),self.t),beta),*self.pars);v,end,vb=derivatives(w);err=partial[:,0]-target
            if np.max(abs(err))<2e-12:break
            if step<4:beta=np.clip(beta-err/v[:,0],left,right)
        A=(f*self.L[1]-partial[:,1])/v[:,0];B=self.L[0]/(2*np.pi*v[:,0])
        C=(f*self.L[2]-partial[:,2]-end+self.B0-2*v[:,1]*A-vb*A*A)/v[:,0]
        D=(self.L[1]/(2*np.pi)-(v[:,1]+vb*A)*B)/v[:,0];E=-vb*B*B/v[:,0]
        out=w.copy();out[1]=w[1]+A[:,None]*w[2];out[2]=B[:,None]*w[2]
        out[3]=w[3]+2*A[:,None]*w[4]+(A*A)[:,None]*w[5]+C[:,None]*w[2]
        out[4]=B[:,None]*w[4]+(A*B)[:,None]*w[5]+D[:,None]*w[2]
        out[5]=(B*B)[:,None]*w[5]+E[:,None]*w[2]
        return out,beta,np.max(abs(err))

def common(P):
    avg=P.mean(axis=0);a=P-avg;d=.05
    n=np.sqrt(d*d+(a[:,0]@a[:,0]));dn=a[:,0]@a[:,1]/n
    return avg+np.array([n-d,dn,(a[:,1]@a[:,1]+a[:,0]@a[:,2]-dn**2)/n])
def main(cfg,out):
    out.mkdir(exist_ok=True);tic=time.perf_counter();world=[World(l,cfg) for l in cfg['phases']];ob=[];rows=[]
    for M in world:
        o=app.native.disk_obstacles(M.lam);ss,uu=np.meshgrid(np.linspace(0,app.W,12),2*np.pi*(np.arange(487)+.11)/487,indexing='ij')
        w=M.rim.jet(ss,uu);n=np.cross(w[1],w[2]);n/=np.linalg.norm(n,axis=1)[:,None];o['incoming-annulus']=(w[0],n);ob.append(o)
    for j,(npan,nu,nth,off) in enumerate(cfg['layouts']):
        gr,gw=roots_legendre(4);gr=(gr+1)/2;gw/=2;edges=np.linspace(0,2*np.pi,npan+1);ds=2*np.pi/npan
        b=(edges[:-1,None]+ds*gr).ravel();weights=np.tile(gw,npan)*ds
        # Shift a separate quadrature on the same physical curves, leaving every defining root fixed.
        audits=(np.arange(npan*4)+.37)*2*np.pi/(npan*4);theta=(np.arange(nth)+off)*2*np.pi/nth
        us=np.unique(np.r_[np.linspace(.009,.991,nu),0,.0002,.002,.006,.025,.985,.999,1,1.09,1.38,1.74,1.93])
        final=[[] for _ in world];raws=[[] for _ in world];before=[[] for _ in world];source=[[] for _ in world];pars=[];marks=[];length=[];aud=[];roundoff=0;seam=[];start=time.perf_counter()
        for ii,u in enumerate(us):
            work=[M.jet(np.full(len(b),u),b) for M in world]
            L=np.stack([integrate(w,weights) for w in work]);tar=common(L);co=[];individual=[];audits_per=[];angles=[]
            for i,(M,w) in enumerate(zip(world,work)):
                z=solve(w,weights,tar);co.append(z)
                Q=Mark(M,u,edges,b,w,weights,z);W,beta,res=Q.points(theta);roundoff=max(roundoff,res);final[i].append(W);angles.append(beta)
                b0=M.jet(np.full(len(audits),u),audits);raws[i].append(b0)
                Lcheck=integrate(scale(b0,*z),np.ones(len(audits))*2*np.pi/len(audits))
                audits_per.append(Lcheck);before[i].append(M.jet(np.full(len(theta),u),theta));source[i].append(w)
                individual.append([float(np.max(abs(W[2]*W[2]),axis=None)),float(np.min(np.linalg.norm(W[1],axis=1)))])
                if u==0:
                    wf=M.rim.jet(np.full(len(theta),app.W),theta);seam.append([float(np.max(abs(W[h]-wf[h]))) for h in range(6)])
            pars.append(co);marks.append(angles);length.append([L.tolist(),tar.tolist()]);aud.append(audits_per)
            if ii==0 or (ii+1)%10==0:print('TRUE_ARCLENGTH_CAP_SLICE',j,ii+1,len(us),u,np.min(np.array(co)[:,0]),np.max(np.array(co)[:,0]),flush=True)
        t=np.repeat(us,nth);tau=np.tile(theta,len(us));T={}
        for tag,data in [('radial-shape',before),('resized-registered',final)]:
            ws=[np.concatenate(v,axis=1) for v in data];f=[app.fundamental(v) for v in ws];G=np.array([z[1] for z in f]);mean=G.mean(axis=0)
            Li=np.linalg.inv(np.linalg.cholesky(mean));ev=np.linalg.eigvalsh(Li@G@Li.swapaxes(1,2))-1
            kmax=[];areas=[]
            for i,e in enumerate(f):
                ix=np.unravel_index(np.argmax(abs(e[5])),e[5].shape)[0];kmax.append([float(np.max(abs(e[5]))),float(t[ix]),float(tau[ix])]);areas.append(float(np.min(e[3])))
                np.savez_compressed(out/f'{tag}-{j}-{i}.npz',t=t,u=tau,beta=np.array(marks)[:,i,:].ravel() if tag.startswith('resized') else tau,W=ws[i],G=G[i],mean=mean,K=e[5],N=e[2],II=e[4],relative_eigen=ev[i])
            signed,diam=app.cap_stats(ws,ob,np.maximum(2-t,.001))
            T[tag]=dict(max_rel=[float(np.max(abs(z))) for z in ev],relative_angular_peak=float(np.max(np.ptp(G[:,:,1,1],axis=0)/mean[:,1,1])),kappa=kmax,min_area=areas,signed=signed,diameter_lower=diam)
        for i in range(len(world)):
            np.savez_compressed(out/f'raw-analytic-latitude-source-{j}-{i}.npz',t=us,gauss_b=b,gauss_w=weights,W=np.stack(source[i]),cross_b=audits,W_cross=np.stack(raws[i]))
        ar=np.array(aud);per=np.array([z[1] for z in length]);diff=ar-per[:,None,:]
        np.savez_compressed(out/f'whole-cap-material-markings-{j}.npz',t=us,u=theta,all_beta=np.array(marks),a_ap_app=np.array(pars),source_perimeter_jet=np.array([z[0] for z in length]),common_target=per,independent_value_and_derivatives=ar)
        row=dict(layout=cfg['layouts'][j],latitudes=len(us),meridian_durations=[[r.durations.tolist() for r in M.rails] for M in world],exact_rim_sample_errors=seam,angular_inverse_error=roundoff,independent_max_perimeter_relative=float(np.max(abs(diff[:,:,0])/per[:,None,0])),scale_range=[float(np.min(np.array(pars)[:,:,0])),float(np.max(np.array(pars)[:,:,0]))],fields=T,elapsed=time.perf_counter()-start)
        rows.append(row);print('WHOLE_REAL_PHYSICAL_CIRCUMFERENCE_AND_MARKING',j,json.dumps(row),flush=True);(out/'summary.json').write_text(json.dumps(dict(rows=rows,elapsed=time.perf_counter()-tic))+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
