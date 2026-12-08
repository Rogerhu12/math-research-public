"""Update physical torus shapes and their marked harmonic coordinates by the actual inverse metric response."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist, squareform
import anchored as an
import axis
import asym
import harm_world as hw
import support as S
from signed import direction,weightval
from sections import local,signed_witness
T=2*np.pi
steps=np.r_[np.full(12,.018),np.full(8,.48),np.full(2,.015)]
def pack(G):
    return np.stack([G[...,0,0],G[...,0,1],G[...,1,1]],-1)
def unpack(g):
    return g[...,[0,1,1,2]].reshape(g.shape[:-1]+(2,2))
def samples(n,m,off=.29):
    u,x=S.grid(n,m,off)
    u,x=np.broadcast_arrays(u,x)
    return np.stack([u.ravel(),x.ravel()],-1)/T
def fullnorm(g):
    return max(float(direction(a,b)[0].max()) for i,a in enumerate(g) for b in g[:i])
def weights(t):
    return np.maximum(0.,1-3*np.abs(t-np.arange(4)/3))
def diameter(X):
    x=X.reshape(-1,3);ii=ConvexHull(x).vertices;h=x[ii]
    d=squareform(pdist(h));row,col=np.unravel_index(np.argmax(d),d.shape)
    return d[row,col],ii[[row,col]]
class State:
    def __init__(self,m,t,V,n,m0,y,g1,g2):
        self.t=t;self.z=m.z(t);self.axis=m.source(t);self.c=m.c(t);self.V=V
        self.target=m.target;self.u,self.x=S.grid(n,m0)
        self.ug,self.xg=S.grid(g1,g2,.29);self.y=y;self.b,self.a=self.body(V)
        W=self.b.six(self.u,self.x,self.z,self.a)
        self.ob=an.ActualDensity(W,lambda q:(self.b.six(*((T*q).T),self.z,self.a),None),y+V[-2:]*steps[-2:])
        self.G=pack(self.ob.actual);self.X=self.ob.W[:,0,:];self.P=self.ob.chart.P
        self.H=self.P.H;self.inv=axis.inv2(self.H)
        self.wg=self.b.six(self.ug,self.xg,self.z,self.a)
        self.k=local(self.wg)[2].ravel()
        self.D,self.end=diameter(self.wg[...,0,:]);self.fit_order=n
        self.nodeW=W;self.jetc=self.ob.chart.values(self.ob.x,2)[2]
        U=self.ob.T;C=(T*T*self.ob.W[:,[3,4,4,5]]).reshape(-1,2,2,3)
        self.Gx=np.einsum('sikd,sjd->sijk',C,U)+np.einsum('sid,sjkd->sijk',U,C)
    def body(self,v):
        q=v*steps;b=asym.Asymmetric(self.axis.build(self.c+q[:12]),q[12:20]);a=b.solve(self.z,self.target)
        return b,a
    def partial(self,v,want_geom=True):
        b,a=self.body(v);z=self.z;q=T*self.ob.x
        ga=unpack(b.metric(self.u,self.x,z,a))*T*T;gb=unpack(b.metric(*q.T,z,a))*T*T
        X=b.six(*q.T,z,a)[:,0]
        w=b.six(self.ug,self.xg,z,a)
        return ga,gb,X,w
    def column(self,dv,eps=2e-4):
        ob=self.ob;P=self.P
        if np.any(dv[:20]):
            a=self.partial(self.V+eps*dv);b=self.partial(self.V-eps*dv)
            dG,dGx,dX,dw=((j-k)/(2*eps) for j,k in zip(a,b))
            dk=(local(a[3])[2].ravel()-local(b[3])[2].ravel())/(2*eps)
            dC=.5*np.sum(P.inverse*dG,axis=(-1,-2))[...,None,None]*P.C-P.density[...,None,None]*(P.inverse@dG@P.inverse)
            f=dC@P.D
            dp=np.stack([P.solve(-hw.mod.minusdiv(f[...,j],P.k,P.l)) for j in range(2)],-1)
            e,h=ob.tabs
            pp=an.interp(dp,e[0],h[0])-dp[0,0]
            dJ=np.stack((an.interp(dp,e[1],h[0]),an.interp(dp,e[0],h[1])),-1)
            dH=(P.D.swapaxes(-1,-2)@dC@P.D).mean((0,1));di=axis.dinv2(P.H,dH)
        else:
            dGx=np.zeros_like(ob.G);dX=np.zeros_like(self.X);dw=np.zeros_like(self.wg);dk=np.zeros_like(self.k);pp=0.;dJ=np.zeros_like(ob.J);di=np.zeros(2)
        dx=np.einsum('sij,sj->si',ob.inv,np.broadcast_to(dv[-2:]*steps[-2:]-pp,(len(ob.x),2)))
        dJ=dJ+np.einsum('sijk,sk->sij',self.jetc,dx)
        dg=dGx+np.einsum('sijk,sk->sij',self.Gx,dx)
        L=dJ@ob.inv
        dA=ob.inv.swapaxes(-1,-2)@dg@ob.inv-L.swapaxes(-1,-2)@ob.actual-ob.actual@L
        Y=dX+np.einsum('sid,si->sd',ob.T,dx)
        d=dw[...,0,:].reshape(-1,3);x=self.wg[...,0,:].reshape(-1,3)
        i,j=self.end;dD=np.dot(x[i]-x[j],d[i]-d[j])/self.D
        return pack(dA),Y,dk,dD,di
class Model:
    def __init__(self,d):
        self.p=np.array(d['p']);self.R=d['R'];self.target=d['area_target'];rr=d['phases'];kn=np.array([a['t'] for a in rr]);self.c=PchipInterpolator(kn,[a['c'] for a in rr],axis=0);self.z=PchipInterpolator(kn,[a['z'] for a in rr],axis=0)
        self.pitch=np.array(d['previous_pitch']);self.sources={}
    def source(self,t):
        if t not in self.sources:self.sources[t]=axis.Axis(self.p,self.R,(1-t)*self.pitch[0]+t*self.pitch[1])
        return self.sources[t]
def evaluate(model,c,ts,work,y,geo):
    return [State(model,t,weights(t)@c,*work,y,*geo) for t in ts]
def report(st,rad=None):
    if rad is None:rad=st[0].D/10
    A,B=st[0],st[-1]
    marked=[signed_witness(A.X,B.X,sg) for sg in (1,-1)]
    natural=[signed_witness(A.wg[::2,::2,0,:].reshape(-1,3),B.wg[::2,::2,0,:].reshape(-1,3),sg) for sg in (1,-1)]
    return dict(log=fullnorm([o.G for o in st]),period=np.ptp([o.inv for o in st],axis=0).tolist(),density=float(np.max(np.ptp([o.ob.eta for o in st],axis=0))),D0=float(A.D),D1=float(B.D),marked=[i['lower']/A.D for i in marked],native=[i['lower']/A.D for i in natural],focal=max(float(o.k.max()*rad) for o in st),diameter_change=abs(B.D-A.D)/2,min_chart_jac=min(float(o.ob.det.min()) for o in st))
def truegeom(st):
    r=st[0].D/10
    return [S.actual(o.b,o.z,o.a,o.ug,o.xg,r)[2] for o in st]
def newton(st,c,rad,limit,sgnd,phase_floor):
    ns=len(st);nc=c.size;curr=report(st,rad);rows=[];bnds=[];blocks=[]
    marks=[signed_witness(st[0].X,st[-1].X,sg) for sg in (1,-1)]
    for i,o in enumerate(st):
        cols=[o.column(q) for q in np.eye(22)]
        blocks.append(tuple(np.stack(a,axis=-1) for a in zip(*cols)))
    def vec(i,a):
        return (weights(st[i].t)[:,None]*a[None,:]).ravel()
    def add(v,r,t=0):
        rows.append(np.r_[v,t]);bnds.append(r)
    D0=st[0].D;d0=vec(0,blocks[0][3]);d1=vec(ns-1,blocks[-1][3])
    add(d0,limit-D0)
    add(-sgnd*(d1-d0),sgnd*(st[-1].D-D0)-.075)
    for sg,w in zip((1,-1),marks):
        val=weightval(st[0].X,st[-1].X,w)
        du=[]
        for i in (0,ns-1):
            x=st[0].X.copy();y=st[-1].X.copy();d=blocks[i][1];q=[]
            for j in range(22):
                ee=1e-4
                if i==0:change=(weightval(x+ee*d[...,j],y,w)-weightval(x-ee*d[...,j],y,w))/(2*ee)
                else:change=(weightval(x,y+ee*d[...,j],w)-weightval(x,y-ee*d[...,j],w))/(2*ee)
                q.append(change)
            du.append(vec(i,np.array(q)))
        add(.306*d0-du[0]-du[1],val-.306*D0)
    for i,o in enumerate(st):
        for k in np.argsort(o.k)[-36:]:
            add(rad*vec(i,blocks[i][2][k]),.996-rad*o.k[k])
        for j,h in enumerate(st[:i]):
            z,wa,wb=direction(o.G,h.G)
            ids=np.argsort(z)[-18:]
            for k in ids:
                v=vec(i,wa[k]@blocks[i][0][k])+vec(j,wb[k]@blocks[j][0][k])
                add(v,-z[k],-1)
            for n in range(2):
                di=o.inv[n]-h.inv[n];d=vec(i,blocks[i][4][n])-vec(j,blocks[j][4][n])
                for sign in (-1,1):add(sign*d,max(abs(di),phase_floor[n])+.0008-sign*di)
    res=linprog(np.r_[np.zeros(nc),1],A_ub=rows,b_ub=bnds,bounds=[(-.48,.48)]*nc+[(0,None)],method='highs')
    if not res.success:return None,dict(message=res.message)
    return res.x[:-1].reshape(c.shape),dict(predicted=float(res.x[-1]),rows=len(rows),base=curr['log'])
def fd(model,c,st,work,y,g):
    o=st[-1];v=np.zeros(22);v[[0,5,12,14,20,21]]=[.4,-.22,.38,-.19,.11,.08];a,d,k,D,di=o.column(v)
    h=.0005
    p=State(model,o.t,o.V+h*v,*work,y,*g);m=State(model,o.t,o.V-h*v,*work,y,*g)
    out=dict(tensor=float(np.max(abs(a-(p.G-m.G)/(2*h)))/max(np.max(abs(a)),1e-15)),point=float(np.max(abs(d-(p.X-m.X)/(2*h)))),period=float(np.max(abs(di-(p.inv-m.inv)/(2*h)))),focal=float(np.max(abs(k-(p.k-m.k)/(2*h)))),D=float(abs(D-(p.D-m.D)/(2*h))))
    if out['tensor']>3e-4 or out['point']>1e-5:raise ValueError('full inverse chart derivative '+str(out))
    return out
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    old=json.loads((Path('previous')/'released-spatial-axes-and-both-true-periods.json').read_text());model=Model(old)
    ts=np.linspace(0,1,9);work=(31,37);geo=(43,51);y=samples(17,21);c=np.zeros((4,22))
    orig=evaluate(model,c,ts,work,y,geo);base=report(orig);print('full actual joint starting chart',base,flush=True)
    initial=orig[0];end=orig[-1]
    if min(base['marked'])<.309:
        best=None
        for sh in [-.04,.04,-.08,.08,-.12,.12,-.18,.18]:
            for ax in (0,1):
                v=np.zeros(22);v[20+ax]=sh/steps[20+ax]
                o=State(model,1,v,*work,y,*geo);ww=[signed_witness(initial.X,o.X,sg)['lower']/initial.D for sg in (1,-1)]
                if min(ww)<.311:continue
                vv=fullnorm([initial.G,o.G]);key=(abs(sh),vv)
                if best is None or key<best[0]:best=(key,v)
        if best is not None:c[:]=np.linspace(0,1,4)[:,None]*best[1]
    st=evaluate(model,c,ts,work,y,geo);checked=report(st);highgrid=(69,81);hy=samples(27,31,.37)
    def hold(coeff,nt):
        states=evaluate(model,coeff,np.linspace(0,1,nt),(47,55),hy,highgrid);rr=report(states);gg=truegeom(states)
        rr.update(held_ball=min(g['ball'] for g in gg),held_area_range=float(np.ptp([g['area'] for g in gg])),true_formula=max(g['metric_formula'] for g in gg),max_speed_error=max(s.b.speed_error for s in states),mean_log=max(float(direction(s.G,np.mean([a.G for a in states],axis=0))[0].max()) for s in states),max_area_root=max(abs(s.b.support(s.z,127,99)(s.a)-model.target) for s in states))
        return rr
    oldheld=hold(c,17)
    print('joint actual initial independent',oldheld,flush=True)
    verified=fd(model,c,st,work,y,geo)
    print('world full inverse-metric directional verification',verified,flush=True)
    Dlim=max(oldheld['D0'],checked['D0'])*1.0015;r=Dlim/10;sgnd=np.sign(checked['D1']-checked['D0']);pre=np.array(oldheld['period'])
    rep=dict(p=model.p.tolist(),R=model.R,area=model.target,previous_diameter=Dlim/1.0015,source='nine stored states, new continuous componentwise PCHIP c,z; three piecewise linear time increments',original=base,paid_start=oldheld,verification=verified,steps=[],coeff=c.tolist(),held=oldheld)
    save=lambda:(out/'complete-harmonic-metric-physical-shapes-and-witnesses.json').write_text(json.dumps(rep,indent=1))
    save();last=oldheld
    for it in range(5):
        d,diag=newton(st,c,r,Dlim,sgnd,pre)
        print('true focal D signed witness and full chart step',it,diag,flush=True)
        if d is None:break
        accepted=None
        for factor in (1.,.5,.25,.125,.0625,.03125):
            cc=c+factor*d
            try:
                ns=evaluate(model,cc,ts,work,y,geo);rr=report(ns,r)
                if rr['log']>=report(st,r)['log']-1e-6 or rr['focal']>.999 or rr['D0']>Dlim or min(rr['marked'])<.304 or rr['diameter_change']<.037:continue
                hh=hold(cc,17)
                if hh['focal']>.9995 or hh['D0']>Dlim or hh['held_ball']<-1e-7 or min(hh['marked'])<.302 or hh['diameter_change']<.035:continue
                if hh['log']>=last['log']-1e-6:continue
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                print('trial not accepted',factor,str(exc)[:180],flush=True);continue
            accepted=(cc,ns,hh,factor);break
        if accepted is None:break
        c,st,last,fac=accepted;rep['steps'].append(dict(iter=it,factor=fac,model=diag,held=last));rep.update(coeff=c.tolist(),held=last);save();print('accepted full inverse metric geometry',fac,last,flush=True)
    fine=hold(c,33);rep['final_independent']=fine;save();print('fine held closed physical and harmonic field',fine,flush=True)
    for i in (0,len(st)-1):
        o=st[i];np.savez_compressed(out/f'whole-asymmetric-field-{i}.npz',workW=o.nodeW,worldW=o.wg,y=o.y,canonicalX=o.X,canonicalG=o.G,eta=o.ob.eta,period=o.H,control=o.V,shape_c=o.c,z=o.z,a=o.a)
if __name__=='__main__':main()
